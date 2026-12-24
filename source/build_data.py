"""Перенос структуры и названий 78 карт из оригинального database.py.
Исходный текст сохранён в source, а для демонстрации отредактирован в темы для саморефлексии."""
import ast, json
from pathlib import Path
root=Path(__file__).resolve().parent
tree=ast.parse((root/'database.py').read_text(encoding='utf-8-sig'))
cards=next(ast.literal_eval(v.value) for v in ast.walk(tree) if isinstance(v,ast.Assign) and isinstance(v.value,ast.List) and len(v.value.elts)==78)
themes=[r.split('|') for r in (root/'themes.txt').read_text().splitlines() if r.strip()]
assert len(cards)==len(themes)==78
symbols=['✦','☿','☾','♀','♜','✧','♡','⚔','☀','✵','⊙','⚖','◇','❋','♒','♄','ϟ','✶','☽','☀','♬','◎']
suits=[('Кубки','♧'),('Мечи','†'),('Жезлы','✴'),('Пентакли','✧')]
ranks=['Туз','II','III','IV','V','VI','VII','VIII','IX','X','Паж','Рыцарь','Королева','Король']
mapping={v["name_ru"]:Path(v["file"]).name for v in json.loads((root/"cards_mapping.json").read_text(encoding="utf-8"))["cards"]}
assert len(mapping)==79
out=[]
for i,(c,t) in enumerate(zip(cards,themes)):
 assert len(t)==3 and set(c['interpretations'])=={'Общее','Любовь','Финансы'}
 suit,symbol=('Старшие арканы',symbols[i]) if i<22 else suits[(i-22)//14]
 rank=str(i).zfill(2) if i<22 else ranks[(i-22)%14]
 out.append({'id':i,'name':c['name'],'image':'assets/deck/'+mapping[c['name']],'suit':suit,'rank':rank,'symbol':symbol,'themes':t})
(root.parent/'dist/cards.js').write_text('const CARDS = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
print(f'{len(out)} карт, {sum(len(c["themes"]) for c in out)} тем.')
