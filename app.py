def run(data):
    budget=data['budget']; turns=data['turns']
    if not isinstance(budget,int) or isinstance(budget,bool) or budget<0: raise ValueError('invalid budget')
    seen=set()
    for t in turns:
        ident=t['id']; cost=t['cost']; messages=t['messages']
        if not isinstance(ident,str) or not ident or ident in seen or not isinstance(cost,int) or isinstance(cost,bool) or cost<0 or not isinstance(messages,list) or not messages or any(not isinstance(m,str) for m in messages):
            raise ValueError('invalid or duplicate turn')
        seen.add(ident)
    selected=[]; used=0
    for t in reversed(turns):
        if used+t['cost']>budget: break
        selected.append(t); used+=t['cost']
    selected.reverse()
    return {'turns':selected,'used':used,'omitted_ids':[t['id'] for t in turns[:len(turns)-len(selected)]]}


if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='Path to input JSON')
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding='utf-8'))
    print(json.dumps(run(data), ensure_ascii=False, indent=2, allow_nan=False))
