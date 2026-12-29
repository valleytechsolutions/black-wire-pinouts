"""Validate all catalog references and original hashes without modifying files."""
import hashlib,json,pathlib,sys
ROOT=pathlib.Path(__file__).resolve().parents[1];LIB=ROOT/'library'
def main():
 c=json.loads((LIB/'catalog.json').read_text('utf-8'));manifest=json.loads((LIB/'manifest.json').read_text('utf-8'));errors=[]
 if ' · Collection ' in c.get('edition','') and c['edition'].rsplit(' · Collection ',1)[1]!=c['editionInfo']['snapshot']:
  errors.append('Display edition and collection snapshot differ')
 records=[*c['boards'],*c.get('makerParts',[])];ids=[r['id'] for r in records]
 if json.loads((LIB/'maker-parts.json').read_text('utf-8'))['parts']!=c.get('makerParts',[]):errors.append('Standalone maker catalog differs from app catalog')
 if len(ids)!=len(set(ids)):errors.append('Duplicate listing IDs')
 known={b['id'] for b in c['boards']};hashes={};paths=set(manifest)
 guides=c.get('wiringGuides',[])
 if guides:
  if json.loads((LIB/'wiring-guides.json').read_text('utf-8'))['guides']!=guides:errors.append('Standalone wiring catalog differs')
  guideids={g['id'] for g in guides};makerids={p['id'] for p in c.get('makerParts',[])}
  if len(guideids)!=len(guides):errors.append('Duplicate wiring IDs')
  for g in guides:
   a=g['image'];hashes[a['file']]=a['hash']
   if a['file'] not in paths:errors.append('Unlisted wiring image: '+g['id'])
   if not g.get('rights') or not g.get('review') or not g.get('sources'):errors.append('Missing wiring provenance: '+g['id'])
   if g.get('kind')!='wiring-guide' or a.get('type')!='original connection diagram':errors.append('Wrong wiring classification: '+g['id'])
   if not set(g.get('relatedParts',[]))<=makerids or not set(g.get('relatedGuides',[]))<=guideids:errors.append('Broken wiring crosslink: '+g['id'])
  if c['stats'].get('wiringGuides')!=len(guides) or c['stats'].get('wiringDiagrams')!=len(guides):errors.append('Incorrect wiring counts')
 for p in manifest:
  rel=pathlib.PurePosixPath(p)
  if rel.is_absolute() or '..' in rel.parts or '\\' in p or ':' in p:errors.append('Unsafe path: '+p);continue
  if not (LIB/p).is_file():errors.append('Missing manifest file: '+p)
 for r in records:
  for bid in r.get('boardIds',[]):
   if bid not in known:errors.append('Unknown linked board: '+bid)
  for a in r.get('assets',[]):
   for field in ['file','thumb','display','vector','modelOriginal']:
    if a.get(field) and a[field] not in paths:errors.append('Unlisted '+field+': '+a[field])
   for field,hashfield in [('file','hash'),('modelOriginal','modelOriginalHash')]:
    if a.get(field) and a.get(hashfield):
     p=a[field]
     if p in hashes and hashes[p]!=a[hashfield]:errors.append('Contradictory source hash: '+p)
     hashes[p]=a[hashfield]
   if not a.get('rights') or not a.get('review'):errors.append('Missing rights/review: '+a['id'])
 for p,h in hashes.items():
  if (LIB/p).is_file() and hashlib.file_digest((LIB/p).open('rb'),'sha256').hexdigest()!=h:errors.append('Hash mismatch: '+p)
 assets=[a for b in c['boards'] for a in b['assets']]
 expected={'trackedBoards':len(c['boards']),'boardsWithFiles':sum(bool(b['assets']) for b in c['boards']),'referenceEntries':len(assets),'physicalPinouts':sum(a['type']=='pinout image' for a in assets),'makerRecords':len(c.get('makerParts',[]))}
 for k,n in expected.items():
  if c['stats'][k]!=n:errors.append('Incorrect statistic: '+k)
 report={'snapshot':c['editionInfo']['snapshot'],'listings':len(records),'manifestPaths':len(manifest),'hashedFiles':len(hashes),'errors':errors}
 print(json.dumps(report,indent=2));return bool(errors)
if __name__=='__main__':sys.exit(main())
