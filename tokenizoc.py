""" This program splits occitan texts in sentences and occitan sentences in words. """


import pickle
import os
import re

listeloc={}

if os.path.exists('dicos/locus_auvern.pkl'):
	with open('dicos/locus_auvern.pkl', 'rb') as f:
		listeloc["auvern"] = pickle.load(f)
else:
	listeloc["auvern"]=[]

if os.path.exists('dicos/locus_gascon.pkl'):
	with open('dicos/locus_gascon.pkl', 'rb') as f:
		listeloc["gascon"] = pickle.load(f)
else:
	listeloc["gascon"]=[]

if os.path.exists('dicos/locus_lemosin.pkl'):
	with open('dicos/locus_lemosin.pkl', 'rb') as f:
		listeloc["lemosin"] = pickle.load(f)
else:
	listeloc["lemosin"]=[]

if os.path.exists('dicos/locus_lengadoc.pkl'):
	with open('dicos/locus_lengadoc.pkl', 'rb') as f:
		listeloc["lengadoc"] = pickle.load(f)
else:
	listeloc["lengadoc"]=[]

if os.path.exists('dicos/locus_provenc.pkl'):
	with open('dicos/locus_provenc.pkl', 'rb') as f:
		listeloc["provenc"] = pickle.load(f)
else:
	listeloc["provenc"]=[]

if os.path.exists('dicos/locus_vivaraup.pkl'):
	with open('dicos/locus_vivaraup.pkl', 'rb') as f:
		listeloc["vivaraup"] = pickle.load(f)
else:
	listeloc["vivaraup"]=[]

if os.path.exists('dicos/locus_fr.pkl'):
	with open('dicos/locus_fr.pkl', 'rb') as f:
		listeloc["fr"] = pickle.load(f)
else:
	listeloc["fr"]=[]
	

ponctuations=r'\.\?\!;;:,…\[\]\(\)\{\}"«»/\\^_`\*”“„‘´\$\#\%‰\&\+<>=\`\|\~\*\ë£ƒ¥€¿¡¢¥─—¯¤¯´±°¹²³™¶'

pasciv=r'([^A-ZÁÀÂÄÈÉÊËÌÍÎÏÒÓÔÖÙÚÛÜÇers ]|[^mlM]e|[^M]me|[^l]le|[^M]lle|[^ M]M|[^ ]MM|[^DPg]r|[^M]gr]|[^er]s|[^lmM]es|[^PDg]rs|[^l]les|[^M]lles]|[^M]mes|[^M]grs]|[^MJ ][A-ZÁÀÂÄÈÉÊËÌÍÎÏÒÓÔÖÙÚÛÜÇ]|[^ ][MJ][A-ZÁÀÂÄÈÉÊËÌÍÎÏÒÓÔÖÙÚÛÜÇ])'


motifs=[
	(r'([^'+ponctuations+r'\s×]*?)([\.]?)([^'+ponctuations+r'\s×]*?)@([^'+ponctuations+r'\s×]*?)\.([^'+ponctuations+r'\s×]*?)',5),
	(r'http://(([^'+ponctuations+r'\s×]|[/\.])+)',2),
	(r'www\.(([^'+ponctuations+r'\s×]|[/\.])+)',2),
	(r'(([^'+ponctuations+r'\s×]|[/\.])+)\.(org|com|fr|net|eu|it|bzh|cat|tv)',3),
	(r'([0-9]{1,2})(\/|\-|\.)([0-9]{1,2})(\/|\-|\.)([0-9]{4})', 5),
	(r'([0-2])?([0-9])(\/|\-|\.)([0])?([1-9])(\/|\-|\.)([0-9]{2})', 7),
	(r'([0-2])?([0-9])(\/|\-|\.)([1])?([0-2])(\/|\-|\.)([0-9]{2})', 7),
	(r'([3])?([0-1])(\/|\-|\.)([0])?([1-9])(\/|\-|\.)([0-9]{2})', 7),
	(r'([3])?([0-1])(\/|\-|\.)([1])?([0-2])(\/|\-|\.)([0-9]{2})', 7),
	(r'([0-9]{4})(\/)([0-9]{1,2})(\/|\-|\.)([0-9]{1,2})', 5),
	(r'([0-9]{2})(\/|\-|\.)([0])?([1-9])(\/|\-|\.)([0-2])?([0-9])', 7),
	(r'([0-9]{2})(\/|\-|\.)([1])?([0-2])(\/|\-|\.)([0-2])?([0-9])', 7),
	(r'([0-9]{2})(\/|\-|\.)([0])?([1-9])(\/|\-|\.)([3])?([0-1])', 7),
	(r'([0-9]{2})(\/|\-|\.)([1])?([0-2])(\/|\-|\.)([3])?([0-1])', 7),
	(r'([0-2])?([0-9])(\/)([0])?([1-9])', 5),
	(r'([0-2])?([0-9])(\/)([1])?([0-2])', 5),
	(r'([3])?([0-1])(\/)([0])?([1-9])', 5),
	(r'([3])?([0-1])(\/)([1])?([0-2])', 5),
	(r'([0])([1-9])(\/|\-)([0-9]{4})', 4),
	(r'([1])([0-2])(\/|\-)([0-9]{4})', 4),
	(r'([0])([1-9])(\/)([4-9])([0-9])', 5),
	(r'([1])([0-2])(\/)([4-9])([0-9])', 5),
	(r'([0])([1-9])(\/)([3])([2-9])', 5),
	(r'([1])([0-2])(\/)([3])([2-9])', 5),
]

def UpperOrNot(locmaj):
	locmaj=re.sub(r'^à', r'À', locmaj)
	locmaj=re.sub(r'^á', r'A', locmaj)
	locmaj=re.sub(r'^ä', r'Ä', locmaj)
	locmaj=re.sub(r'^â', r'Â', locmaj)
	locmaj=re.sub(r'^é', r'É', locmaj)
	locmaj=re.sub(r'^è', r'È', locmaj)
	locmaj=re.sub(r'^ë', r'Ë', locmaj)
	locmaj=re.sub(r'^ê', r'Ê', locmaj)
	locmaj=re.sub(r'^ì', r'Ì', locmaj)
	locmaj=re.sub(r'^í', r'Í', locmaj)
	locmaj=re.sub(r'^ï', r'Ï', locmaj)
	locmaj=re.sub(r'^î', r'Î', locmaj)
	locmaj=re.sub(r'^ò', r'Ò', locmaj)
	locmaj=re.sub(r'^ó', r'Ó', locmaj)
	locmaj=re.sub(r'^ô', r'Ô', locmaj)
	locmaj=re.sub(r'^ö', r'Ö', locmaj)
	locmaj=re.sub(r'^ù', r'Ù', locmaj)
	locmaj=re.sub(r'^ú', r'Ú', locmaj)
	locmaj=re.sub(r'^û', r'Û', locmaj)
	locmaj=re.sub(r'^ü', r'Ü', locmaj)
	locmaj=re.sub(r'^ç', r'Ç', locmaj)
	locmaj=re.sub(r'^ñ', r'Ñ', locmaj)
	
	if re.search(r'^[abcdefghijklmnopqrstuvwxyz]', locmaj):
		premcar=locmaj[0]
		premcarmaj=premcar.upper()
		
		locmaj=locmaj[1:len(locmaj)]
		locmaj=premcarmaj+locmaj
		
	return locmaj
		


def splitSentences(texte):

	texte=texte.replace('§', '')

	texte=re.sub(r'<br ?/? ?>', r'§', texte)

	#Point suivi d'une majuscule (sauf si précédé d'une civilité ou une initiale)
	texte=re.sub(pasciv+r'([\.\?\!…]) ([A-ZÁÀÂÄÈÉÊËÌÍÎÏÒÓÔÖÙÚÛÜÇÆŒ"”“«»])', r'\g<1>\g<2>§\g<3>', texte)

	#Autres points suivis d'une majuscule 
	texte=re.sub(r'([\?\!…]) ([A-ZÁÀÂÄÈÉÊËÌÍÎÏÒÓÔÖÙÚÛÜÇÆŒ"”“«»])', r'\g<1>§\g<2>', texte)
	
	#Point (sauf normal et suspension) pas suivi de guillement
	texte=re.sub(r'([\?\!])', r'\g<1>§', texte)
	
	#Trois points sans espace
	texte=re.sub(r'([…])([A-ZÁÀÂÄÈÉÊËÌÍÎÏÒÓÔÖÙÚÛÜÇÆŒ])', r'\g<1>§\g<2>', texte)
	
	#Après deux points guillemets
	texte=re.sub(r': ?([«"”“])', r':§\g<1>', texte)
	
	#Guillemet suivant une ponctuation
	texte=re.sub(r'([\.\?\!…])( ?)([»"”“])', r'\g<1>\g<2>\g<3>§', texte)
	
	#Guillemets d'affilée
	texte=re.sub(r'» ?«', r'»§«', texte)
	texte=re.sub(r'(["”“]) ?(["”“])', r'\g<1>§\g<2>', texte)
	
	
	#Si la phrase commence par un guillemet mais qu'il n'y en a pas de fin, on isole le guillemet
	texte=re.sub(r'(^|§) ?([«])([^»§]*?)(§|$)', r'\g<1>§\g<2>§\g<3>\g<4>', texte)
	texte=re.sub(r'(^|§) ?(["”“])([^"”“§]*?)(§|$)', r'\g<1>§\g<2>§\g<3>\g<4>', texte)
	
	#Si la phrase finit par un guillemet mais qu'il n'y en a pas de début, on isole le guillemet
	texte=re.sub(r'(^|§)([^«§]*?)([»]) ?(§|$)', r'\g<1>\g<2>§\g<3>§\g<4>', texte)
	texte=re.sub(r'(^|§)([^"”“§]*?)(["”“]) ?(§|$)', r'\g<1>\g<2>§\g<3>§\g<4>', texte)
	
	#Si la phrase commence et finit par un guillemet, sans guillement entre, on isole les guillemets
	texte=re.sub(r'(^|§) ?([«])([^«»§]*?)([»]) ?(§|$)', r'\g<1>§\g<2>§\g<3>§\g<4>', texte)
	texte=re.sub(r'(^|§) ?(["”“])([^"”“§]*?)(["”“]) ?(§|$)', r'\g<1>§\g<2>§\g<3>§\g<4>', texte)
	
	#S'il y a un guillemet ouvrant mais pas de fermant avant la fin
	texte=re.sub(r'([«])([^»§]*?)(§|$)', r'§\g<1>§\g<2>\g<3>', texte)
	
	#S'il y a un guillemet fermant mais pas d'ouvrant avant la fin
	texte=re.sub(r'(^|§)([^«§]*?)([»])', r'\g<1>\g<2>§\g<3>§', texte)
	
	
	
	#Si la phrase commence par un guillement de fin, on l'isole
	texte=re.sub(r'(^|§) ?([»])', r'\g<1>§\g<2>§', texte)
	
	#On nettoie
	texte=re.sub(r'§([ ]{1,})', r'§', texte)
	texte=re.sub(r'([ ]{1,})§', r'§', texte)
	texte=re.sub(r'([§]{2,})', r'§', texte)
	texte=texte.strip(' ')
	texte=texte.strip('§')
	
	
	phrases=texte.split('§')
	
	return phrases
	
	
	


def tokenize(phrase, langvar):
	
	var=langvar
	var=re.sub('-grclass', '', var)
	var=re.sub('oc-', '', var)

	
	#On nettoie
	phrase=re.sub(r'[\s]', r' ', phrase)
	phrase=re.sub(r'([ ]{2,})', r' ', phrase) 
	phrase=re.sub(r'¬', r' ', phrase) 
	phrase=re.sub(r'®', r' ', phrase) 
	phrase=re.sub(r'§', r' ', phrase) 
	phrase=re.sub(r'©', r' ', phrase)
	phrase=re.sub(r'×', r' ', phrase)
	phrase=re.sub(r'’', r"'", phrase) 

	#On supprime les espaces et apostrophes dans les locutions
	
	#On récupère la liste des locutions de la variété
	if var in listeloc:
		locus=listeloc[var]
	else:
		locus=[]
	
	#Pour chaque locution
	for locu in locus:
	
		#On remplace la locution en minuscules par la même avec ¬ et ® à la place d'espace et apostrophe
		locpe=locu
		locpe=locpe.replace(' ', '¬')
		locpe=locpe.replace("'", '®')
		
		phrase=re.sub(r'(^| |©|§|['+ponctuations+r'])'+locu+r'( |©|§|['+ponctuations+r']|$)', r"\g<1>"+locpe+r"\g<2>", phrase)
		
		#On remplace la locution en majuscules par la même avec ¬ et ® à la place d'espace et apostrophe
		locmaj=UpperOrNot(locu)
		locmajpe=locmaj
		locmajpe=locmajpe.replace(' ', '¬')
		locmajpe=locmajpe.replace("'", '®')
		
		phrase=re.sub(r'(^| |©|§|['+ponctuations+r'])'+locmaj+r'( |©|§|['+ponctuations+r']|$)', r"\g<1>"+locmajpe+r"\g<2>", phrase)

		
	#On encadre les sites, mails et dates avec ¬× et ×¬
	for pattern in motifs:
		motif=pattern[0]
		nbpar=pattern[1]
		nbg=nbpar+3
		
		replace=r'\g<1>¬×\g<2>×¬\g<'+str(nbg)+r'>'
		
		while re.search(r'(^| |©|§|['+ponctuations+r'])('+motif+r')( |©|§|['+ponctuations+r']|$)', phrase):
			phrase=re.sub(r'(^| |©|§|['+ponctuations+r'])('+motif+r')( |©|§|['+ponctuations+r']|$)', replace , phrase)
			
	#On met un séparateur à la place des espaces
	phrase=phrase.replace(' ', '©§©')
	
	
	#On change l'apostrophe si elle est dans un mot composé
	while re.search(r"(§|©)([^§©]+)\-([^§©]+)'", phrase):
		phrase=re.sub(r"(§|©)([^§©]+)\-([^§©]+)'", r"\g<1>\g<2>-\g<3>ð", phrase)
	while re.search(r"(§|©)'([^§©]+)\-([^§©]+)'", phrase):
		phrase=re.sub(r"(§|©)'([^§©]+)\-([^§©]+)", r"ð\g<1>\g<2>-\g<3>", phrase)
	
	#On met le séparateur avant l'apostrophe des pronoms gascons
	if var=="gascon":
		while re.search(r"([^§])'([mtscucn]|ns|vs|us)( |©|§|-|["+ponctuations+r"]|$)", phrase):
			phrase=re.sub(r"([^§])'([mtscucn]|ns|vs|us)( |©|§|-|["+ponctuations+r"]|$)", r"\g<1>§'\g<2>\g<3>", phrase)
	
	#On met le séparateur avant le tiret des pronoms
	#pronoms forme pleine
	while re.search(r"([^§])-([mts]e|l[oa]s?|[nv]os|nse|vs?e|li|lor|a[ct]|vò|i|z|ne|o|ba|v)( |©|-|§|["+ponctuations+r"]|$)", phrase):
		phrase=re.sub(r"([^§])-([mts]e|l[oa]s?|[nv]os|nse|vs?e|li|lor|a[ct]|vò|i|z|ne|o|ba|v)( |©|-|§|["+ponctuations+r"]|$)", r"\g<1>§-\g<2>\g<3>", phrase)
	#pronoms forme élidée et apostrophe
	while re.search(r"([^§])-([mtlvdsn]|ns|vs?)'", phrase):
		phrase=re.sub(r"([^§])-([mtlvdsn]|ns|vs?)'", r"\g<1>§-\g<2>'", phrase)
	#pronoms forme élidée et tiret
	while re.search(r"([^§])-([mtlvdsn]|ns|vs?)-", phrase):
		phrase=re.sub(r"([^§])-([mtlvdsn]|ns|vs?)-", r"\g<1>§-\g<2>-", phrase)

	#On met le séparateur avant l'apostrophe i gascons
	if var=="gascon":
		phrase=re.sub(r"([mtlsdnvd]|qu|ns|vs)'i( |©|-|§|["+ponctuations+r"]|$)", r"\g<1>'§i\g<2>", phrase)
		phrase=re.sub(r"([^§])'i( |©|§|-|["+ponctuations+r"]|$)", r"\g<1>§'i\g<2>", phrase)
		
	#On met le séparateur après les autres apostrophes
	phrase=re.sub(r"([^§])'([^§])", r"\g<1>'§\g<2>", phrase)
	
	#On remet les apostrophes des mots composés
	phrase=phrase.replace("ð", "'")
	
		
	#On met le séparateur avant et après les ponctuations
	phrase=re.sub(r"([^§©])(["+ponctuations+r"])", r"\g<1>§\g<2>", phrase)
	phrase=re.sub(r"(["+ponctuations+r"])([^©§])", r"\g<1>§\g<2>", phrase)
	
	#On vire le séparateur avant et après le point s'il n'y a pas d'espace
	phrase=re.sub(r"§\.§", r".§", phrase)
	phrase=re.sub(r"\.§", r".", phrase)
	
	#On vire le séparateur après le point s'il s'agit d'une initiale ou d'un sigle
	phrase=re.sub(r"§(©?)([A-ZÁÀÂÄÈÉÊËÌÍÎÏÒÓÔÖÙÚÛÜÑÇÆŒ\.\-]+)§\.©", r"§\g<1>\g<2>.©", phrase)
	
	#On vire les séparateurs dans les motifs de site, mail et date et on supprime les ¬× ×¬
	while re.search(r'¬×([^×]*?)§', phrase):
		phrase=re.sub(r'¬×([^×]*?)§', r'¬×\g<1>', phrase)
	phrase=phrase.replace('¬×', '')
	phrase=phrase.replace('×¬', '')
	
	
	#On enlève les séparateurs en début et en fin de phrase
	phrase=re.sub(r"^([©§]*?)([^©§])(.+)([^©§])([©§]*?)$", r"\g<2>\g<3>\g<4>", phrase)
	
	
	#On découpe et on convertit
	phrase=phrase.split('§')
	
	#Liste des mots
	sortie=[]
	
	#Pour chaque mot
	for mot in phrase:
	
		#On regarde s'il faut des espaces avant et après
		if re.search(r'^©([^©]+)©$', mot):
			join="both"
		elif re.search(r'^©([^©]+)$', mot):
			join="left"
		elif re.search(r'^([^©]+)©$', mot):
			join="right"
		else:
			join="no"
		
		#On vire les indicateurs d'espace
		mot=mot.replace('©', '')
		
		#On remplace les ¬ et ® (locutions) par espace et apostrophe
		mot=mot.replace('¬', ' ')
		mot=mot.replace('®', "'")
		
		#On ajoute à la liste des mots
		sortie.append((mot, join))
		

	return sortie
