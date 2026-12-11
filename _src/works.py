import json
old=json.load(open('src/items_old.json'))
items=[]
for it in old:
    it=dict(it); it['imgs']=[f"{it['id']}-{n+1}" for n in range(len(it['imgs']))]; items.append(it)
by={i['id']:i for i in items}
by['sand-drawing'].update(
 title="Lapsepõlve salapaik", title_en="A Childhood Hideaway",
 note="Väiksena oli meil naabritüdrukuga maakodu rannas oma salapaik. Kaunistasime seda leitud aaretega ja mängisime seal niisama. Pehme rannaliiv oli meie lõputu lõuend, kuhu joonistasime oma fantaasiamaailmu. Nii lihtsalt saime luua endile täiesti erilise koha, mis siiani on helgelt hinges meeles.",
 note_en="When we were little, my neighbour and I had our own secret spot on the beach at our country house. We decorated it with treasures we found and just played there. The soft beach sand was our endless canvas where we drew our fantasy worlds. So easily, we created a truly special place for ourselves, one that I still fondly hold in my heart today.")
by['mermaid-tif'].update(title="Vetikajuuksed", title_en="Seaweed Hair")
TECH_ET="Kuivnõel ja monotüüpia sügavtrükipaberil, taaskasutatud plastmassist alusel"
TECH_EN="Drypoint and monotype on intaglio paper, on a recycled plastic base"
def pr(id,title,title_en,cls,imgs,medium,medium_en,mshort,mshort_en,size,size_en,edition,note,note_en):
    d=dict(id=id,cat="prints",title=title,title_en=title_en,medium=medium,medium_en=medium_en,mshort=mshort,mshort_en=mshort_en,
      size=size,size_en=size_en,edition=edition,year="2024",avail=False,ask="Küsi selle trüki kohta",ask_en="Ask about this print",
      note=note,note_en=note_en,cls=cls,imgs=imgs)
    return {k:v for k,v in d.items() if v not in (None,"")}
new=[
 pr("haldjas","Haldjas","Fairy","t2",["haldjas-1","haldjas-2"],TECH_ET,TECH_EN,"Kuivnõel ja monotüüpia","Drypoint and monotype","Ø 10 cm","Ø 10 cm","10",
  "Miniatuurne haldjas kujutab valguse ja varju sümbioosi, mille varjundid on välja toodud monotüüpiaga. Plaadi eri tõmmiste tonaalsusemäng sümboliseerib seda, et nii sisemised hirmud ja kahtlused kui ka rõõmuhetked on kõik maagia osad. Valgus ja pimedus loovad koos ilu, mille haldjas hellalt esile toob.",
  "The miniature fairy depicts a symbiosis of light and shadow, the shades of which are brought out in monotype. The play of tonality in the different prints of the plate symbolizes that both inner fears and doubts, as well as moments of joy, are all parts of magic. Light and darkness together create a beauty that the fairy tenderly brings out."),
 pr("draakon","Draakon","Dragon","t3",["draakon-1"],TECH_ET,TECH_EN,"Kuivnõel ja monotüüpia","Drypoint and monotype","Ø 10 cm","Ø 10 cm","10",
  "Fantaasiamaailmast väljunud draakon magab nii õndsalt lillemurul, et tundub justkui päris. Teos ühendab minu mikrobioloogia tausta ja lapsepõlve kujutlusvõime, uurides nähtamatu ja nähtava piiri.",
  "A dragon from a fantasy world sleeps so blissfully on a flower meadow that it seems real. The work combines my microbiology background and childhood imagination, exploring the boundary between the invisible and the visible."),
 pr("harilik-paevakoer","Harilik päevakoer","Garden Tiger Moth","t4",["harilik-paevakoer-1"],
  "Kuivnõel sügavtrükipaberil, taaskasutatud plastmassist alusel","Drypoint on intaglio paper, on a recycled plastic base","Kuivnõel","Drypoint","Ø 9,5 cm","Ø 9.5 cm","10",
  "Silmatorkava tiivamustriga Eestis leiduv liblikas valiti 2021. aasta liblikaks. Hoolimata oma nimest ja välimusest on tegemist hämarikuliblikaga, seega pimeduses öösiti ei ole paljud ta tiibu kohanud. Need mainitud paradoksaalsused olid niivõrd köitvad, et inspireerisid mind jäädvustama teda öövalgusele omase hallskaala raames paberile. Peatumishetk tavaelus, uudses perspektiivis. Vaid oma vaatepunkti muutes võime avastada argielust imesid.",
  "A butterfly found in Estonia with a striking wing pattern was chosen as the 2021 Butterfly of the Year. Despite its name and appearance, it is a moth, so not many people have come across its wings in the dark at night. These paradoxes were so fascinating that they inspired me to capture it on paper in the grayscale frame typical of night light. A moment of pause in ordinary life, in a new perspective. Only by changing our perspective can we discover the wonders of everyday life."),
 pr("kuma","Kuma","Glow","t5",["kuma-1","kuma-2"],
  "Kuivnõel ja monotüüpia sügavtrükipaberil, taaskasutatud tetrapakist alusel","Drypoint and monotype on intaglio paper, on a recycled Tetra Pak base","Kuivnõel ja monotüüpia","Drypoint and monotype","8,4 × 18,5 cm","8.4 × 18.5 cm","15",
  "Ood merele. Maailm maailmas – maastikuvaade, mille pilvemustrist saab näha paralleeluniversumist piiluvaid loomakesi. Pilved ja vee sillerdus on lisatud kasutades monotüüpiat, seega on iga tõmmis tabatud hetk, mis peegeldab pilvede ainulaadsust ja kiiret liikumist, looduse pidevat muutumist.",
  "Ode to the sea. A world within a world – a landscape view in whose cloud pattern you can see little animals peeping in from a parallel universe. The clouds and the iridescence of the water are added using monotype, so each print is a captured moment that reflects the uniqueness and rapid movement of the clouds, the constant change of nature."),
 pr("unenagudes","Unenägudes","In Dreams","t6",["unenagudes-1"],
  "Kuivnõel sügavtrükipaberil, taaskasutatud plastmassist alusel","Drypoint on intaglio paper, on a recycled plastic base","Kuivnõel","Drypoint","Ø 8 cm","Ø 8 cm","10",
  "Teos kujutab magavat kassipoega, kes on end kerra tõmmanud. Peened ja õrnad jooned loovad sooja ning pehme atmosfääri, mida silmitsedes oled osa igapäevaelu poeesiast. Idüll avaneb neile, kes võtavad hetke märkamiseks.",
  "The work depicts a sleeping kitten that has curled up. Fine and delicate lines create a warm and soft atmosphere; looking at it, you become part of the poetry of everyday life. An idyll opens up to those who take a moment to notice."),
]

MU_ET="Maal kujutab kahte merineitsit hetkel, mil nad sirutuvad üksteise poole, katsudes oma peegelpiltide pinda. Neid ümbritseb sügavsinine taust, millel heljuvad valged lillemustrid – viited tsüanotüüpia trükitehnikale. Töö keskmes on liikumine, voogavus ja looduslähedus. Sabade kuldsed kaared on efektsed ka kaugemalt vaatlemiseks, kuid lilleornamentika pakub veetlust lähedalt uurimiseks.\n\nTeos lähtub ümbritsevast kontekstist: lähedal asuva kalatehase minevik on inspireerinud veealust motiivi, samas kui pargi ja taimede lähedus peegeldub taustal. Kompositsioonis on mõjutusi William Morrise illustratiivsusest ning loodusmotiivide korduvusest.\n\nSeinamaal tõlgendab Paavli illustratsioonitänava juhtmotiivi „jalutada pildiraamatus“ kui akent, mille kaudu siseneda fantaasiamaailma. Sinna, kus ka betoonpinnad võivad jutustada lugu. Merineitsid ei ela siin ainult muinasjutus, vaid toovad endaga kaasa koha kihistunud aja, looduse ja unistuse."
MU_EN="The painting shows two mermaids at the moment they reach towards each other, touching the surface of their reflections. They are surrounded by a deep blue background where white floral patterns float – references to the cyanotype printing technique. The heart of the work is movement, flow and closeness to nature. The golden curves of the tails are striking even from a distance, while the floral ornamentation invites a closer look.\n\nThe work grows out of its surroundings: the past of the nearby fish factory inspired the underwater motif, while the nearby park and plants are reflected in the background. The composition carries influences from the illustrative style and repeating nature motifs of William Morris.\n\nThe mural interprets the guiding theme of Paavli Illustration Street, “taking a walk in a picture book”, as a window through which to step into a fantasy world – a place where even concrete surfaces can tell a story. The mermaids do not live here only in fairy tales, but bring with them the layered time, nature and dreams of the place."
new.append(dict(id="puudutus",cat="misc",title="Puudutus",title_en="Touch",
  medium="Seinamaal, Paavli Illustration Street, Paavli 5, Tallinn",medium_en="Mural, Paavli Illustration Street, Paavli 5, Tallinn",
  mshort="Seinamaal",mshort_en="Mural",loc=True,year="2025",avail=False,ask="Võta ühendust",ask_en="Get in touch",
  note=MU_ET,note_en=MU_EN,cls="t1",imgs=["puudutus-1","puudutus-2"]))
new.append(dict(id="rohemu-seinamaal",cat="misc",title="Seinamaaling Rohemu Campusele",title_en="Mural for Rohemu Campus",
  medium="Seinamaal, Eesti Maaülikool, Kreutzwaldi 1, Tartu",medium_en="Mural, Estonian University of Life Sciences, Kreutzwaldi 1, Tartu",
  mshort="Seinamaal",mshort_en="Mural",loc=True,size="52 m²",size_en="52 m²",year="2026",avail=False,ask="Võta ühendust",ask_en="Get in touch",
  note="Tegu on üsna suure kompleksiga, kus tegutsevad nii ühiselamu Rohemu Campus kui ka Rohe Hostel. Kuna seal käib inimesi maailma eri paikadest, sündis teos, mille keskmes on Emake Maa.\n\nTa laseb oma juuksed valla, mis voolavad mägede ja ojadena ning hoiavad maakera oma embuses. Seinamaalist õhkuv ühendav energia jääb omakorda hoidma seda paika ja kõiki inimesi, kes sealt läbi astuvad.",note_en="The mural is in a fairly large complex that houses both the Rohemu Campus student residence and Rohe Hostel. Because people from all over the world pass through, the work was born with Mother Earth at its heart.\n\nShe lets her hair flow free, running like mountains and streams, and holds the globe in her embrace. The unifying energy radiating from the mural will in turn keep watch over this place and everyone who walks through it.",cls="t1",imgs=["rohemu-1","rohemu-2","rohemu-3","rohemu-4"]))

def pa(id,title,title_en,imgs,size,year,note,note_en,cls):
    d=dict(id=id,cat="paintings",title=title,title_en=title_en,size=size,size_en=size,year=year,avail=False,
      ask="Küsi selle maali kohta",ask_en="Ask about this painting",note=note,note_en=note_en,cls=cls,imgs=imgs)
    return {k:v for k,v in d.items() if v not in (None,"")}
new.append(pa("goddess-inner-seas","Sisevete Jumalanna","Goddess of the Inner Seas",["goddess-inner-seas-1"],"60 × 80 cm","2024",
 "Maal kehastab naisenergia metsikut ja kontrollimatut poolt, mis ei karda olla toores, tormiline ega ebamugav. Nii nagu meri võib olla vaikselt voolav või raevukalt möllav, on ka naiselik olemus mitmetahuline ja täis vastandeid.\n\n„Sisevete Jumalanna“ räägib enda kõigi külgede omaksvõtmisest. Nii hellusest kui ka vihast, nii rahust kui ka kaosest. Ta tuletab meelde, et meie sisemaailmas peitub terve ookean, mille sügavused väärivad austust. Maal ajendab vaatajat aktsepteerima oma täielikku mina, mitte ainult neid osi, mis on ühiskonnale mugavad.",
 "The painting embodies the wild and untamed aspects of feminine energy, unafraid to be raw, turbulent, or uncomfortable. Just as the sea can be calm and gently flowing or fiercely raging, the feminine nature is complex and full of contrasts.\n\n“Goddess of Inner Seas” speaks of embracing all parts of the self, both tenderness and anger, both stillness and chaos. It serves as a reminder that within us lies an entire ocean whose depths deserve respect. The painting encourages the viewer to accept their whole self, not only the parts that are comfortable or acceptable to society.","t3"))
new.append(pa("let-me-be-like-water","Luba mul olla nagu vesi","Let Me Be Like Water",["let-me-be-like-water-1"],"60 × 80 cm","2024",
 "~Armastuskiri usaldusele~\n\nMaalil kajastub lihtsuse võlu, kui lased endal olla kantud ja hoitud. Teos tähistab ilu, mida me tihti ei märka – argiseid sädelusi. See on visuaalne sukeldumine vee maailma: helkiv valgus, värskendavad kosed, udu sees peituvad lohevaimud.\n\nLuba end kaotada vormi, mis on voolav, hoomamatu ja pidevas muutumises. Selle maali energia on kerge, kiirgav ja puhastav, justkui hõljuksid rõõmuvoos.",
 "~A Love Letter to Trust~\n\nThe painting reflects the beauty of simplicity, allowing oneself to be carried and held. It celebrates what often goes unnoticed, the quiet sparkles of everyday moments. It is a visual immersion into the realm of water: shimmering light, refreshing cascades, and dragon spirits hidden within the mist.\n\nAllow yourself to dissolve into a form that is fluid, intangible, and ever-changing. The energy of the painting is light, radiant, and cleansing, as if drifting within a current of joy.","t4"))
new.append(dict(pa("divine-feminine-rising","Püha naiselikkuse tärkamine","Divine Feminine Rising",["divine-feminine-rising-1","divine-feminine-rising-2"],"60 × 80 cm","2024",
 "See õlimaal sündis sügavas meditatsioonilises meeleseisundis, kus intuitiivsed sisemised peegeldused võtsid kuju vormide ja värvidena. Kompositsioon aktiveerib loomisväge, pehmet, ent enesekindlat olemisviisi ja imesid.\n\nTaustatoon annab maalile sooja ja toetava atmosfääri, kus saab sündida Jumalanna. Ta saab alguse veest ja merikarbist, mis viitab pühale naiselikkusele. Elu enda vetest vormub pärl, mis transformeerub ohakaks. Ohakad võivad küll okkalised olla, kuid nende õis on imekaunis, särav ja õrn. See paradoksaalsus peegeldab iseenda pehmuse ja samas väärtuse ning väe hoidmist.\n\nKogu lugu kulmineerub vertikaalselt taevasse, kus õrnad tiivad pakuvad edasist juhatust ja ühendust vaimse sfääriga, sisemise häälega, mis kõnetab neid, kes kuulavad.",
 "This oil painting came to life through a meditative state of mind, a space where fluid and intuitive reflections took form in shape and colours. The composition feels like a portal that is meant to activate the feeling of creation, of soft yet confident way of being and miracles.\n\nThe soft pink hues wrap the story within a nurturing atmosphere, where a Goddess can be born. She is formed of water, sourcing from a seashell that is the basis of divine feminine. From the waters of life itself a pearl blooms into a thistle. Thistles can be prickly, but they are also strong, show a strength of character and provide protection against harm.\n\nIt all ascends to ethereal and fragile wings, that hint to connection to the spiritual realm, the inner voice, that guides the ones who listen.","t5"),medium="Õli lõuendil",medium_en="Oil on canvas"))
new.append(dict(pa("kullastunud-veenus","Kullastunud Veenus","Venus Entwined in Gold",["kullastunud-veenus-1"],"46 × 55 cm","2023",
 "Unenäoline naisfiguur lebamas rannaliival kujutab merekohinast ja lainevahust kerkinud Veenust.",
 "A dreamlike female figure lying on the beach sand depicts Venus rising from the murmur of the sea and the foam of the waves.","t6"),
 medium="Akrüül ja õli lõuendil kulla detailidega",medium_en="Acrylic and oil on canvas with gold details"))
new.append(dict(pa("source-of-creation","Loomeväe läte","The Source of Creation",["source-of-creation-1"],"80 × 80 cm","2023",
 "Maal kujutab sümboolset elujõge, läbi mille on põimunud eksistentsi niidid. Veest sünnib ürgnaine, Jumalanna. Tõusev laine haarab ta endasse, samal ajal kui lõuendi rebenenud pind avaneb kui haav või lävi. Teos väljendab ürgset naiselikku väge, mis eksisteerib sünni ja surma vahel, sidudes need ühtseks tervikuks. Nagu mündi kaks poolt, ei saa üks eksisteerida teiseta. Nende kohtumispunktis peitub puhta loova jõu allikas.",
 "The painting depicts a symbolic river of life, interwoven with threads of existence. It gives birth to the primordial woman, a Goddess. A vast wave rises and engulfs her form, while the ruptured surface of the canvas opens like a wound or a threshold. It conveys primal feminine power that exists between death and birth, binding both into a unified whole. Like two sides of a coin, one cannot exist without the other. In this meeting point lies the source of pure creative force.","t2"),medium="Õli lõuendil",medium_en="Oil on canvas"))
new.append(dict(pa("arkamine","Ärkamine","Awakening",["arkamine-1"],"30 × 60 cm","2024","Kuldne hetk, igaveseks jäädvustatud vaikuse võlusse","A golden moment, forever captured in the magic of silence","t1"),medium="Akrüül, õlivärv, õlipastell lõuendil",medium_en="Acrylic, oil paint and oil pastel on canvas"))
EX={'x-ex-gallery':("Näitusevaade","Exhibition view"),'x-ex-wall':("Näitusevaade","Exhibition view"),'x-ex-knit':("Näitusevaade","Exhibition view"),'x-ex-crowd':("Näituse avamine","Exhibition opening"),
 'x-proc-print':("Trükkimise protsess","Printmaking process"),'x-proc-light':("Valguse peegeldus","Reflection of light"),'x-proc-shadow':("Varjuga kontrasti visualiseerimine","Visualising contrast with shadow"),
 'x-framed-dragon':("Raamitud trükk","Framed print"),'x-framed-kitten':("Raamitud trükk","Framed print"),'x-table-kitten':("Raamitud trükk","Framed print"),
 'x-ex-goddess':("Näitusevaade","Exhibition view"),'x-ex-lillemeri':("Näitusevaade","Exhibition view"),'x-ex-sand-1':("Näitusel","At the exhibition"),'x-ex-sand-2':("Näitusevaade","Exhibition view"),'x-ex-tif-1':("Näitusevaade","Exhibition view"),'x-ex-tif-2':('Tartu illustratsioonifestival 2026', 'Tartu Illustration Festival 2026'),'x-ex-tif-3':('Tartu illustratsioonifestival 2026', 'Tartu Illustration Festival 2026'),'x-ex-lillemeri2':("Näitusel","At the exhibition"),'x-ex-alchemy-1':("Näitusevaade","Exhibition view"),'x-ex-alchemy-2':("Näitusel","At the exhibition"),'x-ex-swan':("Näitusevaade","Exhibition view"),'x-ex-kivil-1':("Näitusel","At the exhibition"),'x-ex-kivil-2':("Näitusevaade","Exhibition view"),'x-ex-rest':("Näitusel","At the exhibition"),'rohemu-1':("Valmis seinamaal","The finished mural"),'rohemu-2':("Valmis seinamaal","The finished mural"),'rohemu-3':("Detail","Detail"),'rohemu-4':("Detail","Detail"),'x-ex-source':("Näitusevaade","Exhibition view"),'x-ex-arkamine':("Näitusevaade","Exhibition view"),'x-easel-arkamine':("Molbertil","On the easel"),'x-easel-veenus':("Molbertil","On the easel"),
 'divine-feminine-rising-2':("Mockup paberitrükist","Mockup of the paper print")}
ADD={'iirise-oitsemine-%d'%n:['x-proc-light','x-proc-shadow','x-proc-print','x-ex-gallery','x-ex-wall','x-ex-knit','x-ex-crowd'] for n in range(1,6)}
ADD.update({'draakon':['x-framed-dragon'],'unenagudes':['x-framed-kitten','x-table-kitten'],'goddess-inner-seas':['x-ex-goddess'],'source-of-creation':['x-ex-source'],'arkamine':['x-ex-arkamine','x-easel-arkamine'],'kullastunud-veenus':['x-easel-veenus'],'mermaid':['x-ex-lillemeri','x-ex-lillemeri2'],'sand-drawing':['x-ex-sand-2','x-ex-sand-1'],'mermaid-tif':['x-ex-tif-1','x-ex-tif-2','x-ex-tif-3'],'inner-alchemy':['x-ex-alchemy-1','x-ex-alchemy-2'],'luigeratsanik':['x-ex-swan'],'kivil-istus':['x-ex-kivil-2','x-ex-kivil-1'],'inner-place-of-rest':['x-ex-rest']})
ROM=["I","II","III","IV","V"]
ET_W=["esimene","teine","kolmas","neljas","viimane"]; EN_W=["first","second","third","fourth","final"]
for n in range(5):
    new.append(pr("iirise-oitsemine-%d"%(n+1),"Iirise õitsemine – "+ROM[n],"The Blooming of the Iris – "+ROM[n],"t%d"%(n%6+1),["iirise-oitsemine-%d"%(n+1)],
      "Kuivnõel taaskasutatud plastmassist alusel","Drypoint on a recycled plastic plate","Kuivnõel","Drypoint","Ø 8 cm","Ø 8 cm","10",
      "See on %s teos sarjast „Iirise õitsemine“ (I–V), mis jäädvustab iirise lille elutsüklit.\n\nPiiratud väljaandega kuivnõela graafiline leht on tehtud taaskasutatud materjalile. Plaat – pehme plastik – on eksperimentaalne ja ebatraditsiooniline ning seetõttu ei võimalda luua palju tõmmiseid. Iga trükis on sama unikaalne ja õrn nagu lill ise."%ET_W[n],
      "This is the %s work in the series “The Blooming of the Iris” (I–V), which captures the life cycle of the iris flower.\n\nThis limited-edition drypoint print is made on recycled material. The plate – soft plastic – is experimental and untraditional, and therefore does not allow many prints to be pulled. Each print is as unique and delicate as the flower itself."%EN_W[n]))
    new[-1]["year"]="2022"
# prints first, bookmarks last
paint=[i for i in items if i['cat']!='prints']; book=[dict(i,cat='misc') for i in items if i['cat']=='prints']
_ro=[i for i in new if i['id']=='rohemu-seinamaal']; _rest=[i for i in new if i['id']!='rohemu-seinamaal']
out=paint+_rest[:0]+book[:0]
out=paint+book+_ro+_rest
for i in new+items:
    pass
MED={'goddess-inner-seas':("Õli lõuendil","Oil on canvas"),'let-me-be-like-water':("Akrüül, õli ja india tušš lõuendil","Acrylic, oil and India ink on canvas")}
for i in out:
    if i['id'] in MED: i['medium'],i['medium_en']=MED[i['id']]
PR={'haldjas':80,'draakon':80,'harilik-paevakoer':80,'kuma':70,'unenagudes':70}
for n in range(1,6): PR['iirise-oitsemine-%d'%n]=60
CL_ET="§Trükis tuleb raamimata. Raamitud variandid on olemas vaid mõne trüki puhul ja on kallimad (hind oleneb raamist) – kirjuta mulle ja saadan olemasolevatest pildid.\n\n§Eestisiseselt lisandub postikulu. Trüki saab ka kohapealt järele tulla (Kopli 25a, Tallinn), anna palun ette teada."
CL_EN="§The print comes unframed. I have framed versions of only a few prints, and they cost more (the price depends on the frame) – write to me and I'll send you photos of the ones I have.\n\n§Postage is added within Estonia. You can also pick the print up in person (Kopli 25a, Tallinn) – please let me know in advance."
SER_ET="\n\n§§Kogu seeria (I–V) koos: 250 €."
SER_EN="\n\n§§The whole series (I–V) together: €250."
for i in out:
    if i['id'] in PR:
        i['price']=i['price_en']="%d €"%PR[i['id']] if False else "%d €"%PR[i['id']]
        i['price_en']="€%d"%PR[i['id']]
        i['note']=i['note'].rstrip()+(SER_ET if i['id'].startswith('iirise') else "")+"\n\n"+CL_ET
        i['note_en']=i['note_en'].rstrip()+(SER_EN if i['id'].startswith('iirise') else "")+"\n\n"+CL_EN
TXI=json.load(open('src/textimgs.json'))
for i in out:
    if i['id'] in TXI: i['textimg']=TXI[i['id']]
for i in out:
    i['imgs']=i['imgs']+ADD.get(i['id'],[])
    caps={n:{'et':EX[n][0],'en':EX[n][1]} for n in i['imgs'] if n in EX}
    if caps: i['caps']=caps
import re as _re
for _i in out:
    for _k in ('title','title_en'):
        if _i.get(_k): _i[_k]=_re.sub(r'(?<=\w)-(?=\w)','\u2060-\u2060',_i[_k])   # keep hyphenated words (Fortune-Teller) on one line
json.dump(out,open('src/works.json','w'),ensure_ascii=False,indent=1)
print([ (i['id'],i['cat']) for i in out])
