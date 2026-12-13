#!/usr/bin/env python3
"""Read-only learning path planning; never creates directories or writes notes."""
import argparse
import datetime
import json
import os
from pathlib import Path
from urllib.parse import quote

# 笔记库位置：设了环境变量 LEARNING_VAULT 就用它（没装 Obsidian 时可指向任意文件夹，笔记是普通 Markdown）
DEFAULT_VAULT = Path(os.environ.get('LEARNING_VAULT') or Path.home() / 'Documents' / 'Obsidian Vault').expanduser()
VOCAB = 'LLM Wiki/rules/词表.yaml'
LEARNING_CATEGORY = 'learning-ai'  # 学习笔记的分类代码；文件夹从词表查


def load_categories(vault):
    """词表里的分类：代码 -> 'LLM Wiki/' 下的路径。没有词表（笔记库不是本 Vault）时返回空。"""
    path = Path(vault) / VOCAB
    if not path.is_file():
        return {}
    import yaml
    data = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    return {item['code']: 'LLM Wiki/' + item['path'] for item in data.get('categories', [])}


def learning_root(vault):
    categories = load_categories(vault)
    if categories:
        if LEARNING_CATEGORY not in categories:
            raise KeyError(f'词表里没有分类代码 {LEARNING_CATEGORY}')
        return categories[LEARNING_CATEGORY], categories
    # 笔记库不是 Obsidian Vault（LEARNING_VAULT 指向普通文件夹）时，沿用同样的相对结构
    return 'LLM Wiki/wiki/学习/AI学习', {}

def safe_relative(value):
    p = Path(value)
    if not value.strip() or value in ('.','..') or p.is_absolute() or any(x in ('..', '.') for x in p.parts) or '\\' in value:
        raise ValueError('学科必须是学习与知识内的相对分类，不得越界')
    if value.startswith(('LLM Wiki', '~')):
        raise ValueError('只传学科相对分类，例如经济学或AI与Agent/设计模式')
    return p

def safe_name(value):
    if not value.strip() or any(x in value for x in '/\\\n\r') or value in ('.', '..'):
        raise ValueError('书名和章节名必须是非空文件名片段')
    return value.strip()

def plan(vault, subject=None, course=None, chapter=None, date=None):
    vault = Path(vault).resolve()
    LEARNING_ROOT, categories = learning_root(vault)
    LEARNING_HOME = LEARNING_ROOT + '/00-入口.md'
    result = {'read_only':True,'home':str(vault/LEARNING_HOME),
              'knowledge_root':str(vault/LEARNING_ROOT),
              'cards_dir':str(vault/LEARNING_ROOT/'复习卡'),
              'rules':str(vault/'LLM Wiki/AGENTS.md')}
    if subject:
        relative = safe_relative(subject)
        notes = (vault/LEARNING_ROOT/relative).resolve()
        if not notes.is_relative_to((vault/LEARNING_ROOT).resolve()):raise ValueError('路径越界')
        result['notes_dir']=str(notes)
        result['subject_exists']=notes.is_dir()
        rel_notes=notes.relative_to(vault).as_posix()
        code=next((c for c,v in categories.items() if v==rel_notes),None)
        if categories:
            # 存笔记走门：wiki_register.py save --category <代码>；None 表示这个学科还不是词表分类，需用户确认
            result['category']=code
        if course and chapter:
            date=date or datetime.date.today().isoformat()
            datetime.date.fromisoformat(date)
            stem=f'{safe_name(course)}-{safe_name(chapter)}-{date}'
            card_stem=f'{safe_name(course)}-{safe_name(chapter)}-复习图-{date}'
            result.update(note=str(notes/(stem+'.md')),
                          card_html=str(vault/LEARNING_ROOT/'复习卡'/(card_stem+'.html')),
                          card_png=str(vault/LEARNING_ROOT/'复习卡'/(card_stem+'.png')))
            result['card_html_link']='[查看互动复习卡](<'+quote(Path(result['card_html']).relative_to(vault).as_posix(),safe='/')+'>)'
            result['card_png_link']='![复习图](<'+quote(Path(result['card_png']).relative_to(vault).as_posix(),safe='/')+'>)'
            result['note_exists']=Path(result['note']).exists()
    return result

if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--vault',default=str(DEFAULT_VAULT))
    p.add_argument('--subject');p.add_argument('--course');p.add_argument('--chapter')
    p.add_argument('--date')
    args=p.parse_args()
    try:print(json.dumps(plan(**vars(args)),ensure_ascii=False,indent=2))
    except (ValueError,FileNotFoundError,KeyError) as e:p.exit(2,str(e)+'\n')
