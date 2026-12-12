"""Adds Zhang Yimou to filmmakers.json. Runtimes and cinematographers checked against English Wikipedia (2026-12-11)."""
import json, os

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'filmmakers.json')

def film(title, year, runtime, synopsis, why_watch, visual_style, themes):
    return dict(title=title, year=year, synopsis=synopsis, why_watch=why_watch,
                visual_style=visual_style, themes=themes, runtime=runtime)

ZHANG = {
  "name": "Zhang Yimou",
  "nationality": "chinese",
  "birth_year": 1950,
  "death_year": None,
  "era": "contemporary",
  "tagline": "A cinematographer's eye turned on color, ritual, and stubborn ordinary people",
  "bio": "Zhang Yimou grew up in Xi'an and spent the Cultural Revolution working on a farm and in a textile mill before entering the Beijing Film Academy when it reopened. He started as a cinematographer, shooting Chen Kaige's Yellow Earth, and his first film as director, Red Sorghum, won the Golden Bear in Berlin. With Gong Li he made a run of films in the late 1980s and early 1990s, Ju Dou, Raise the Red Lantern, The Story of Qiu Ju, To Live, that put the Fifth Generation on the world map, and several of them were banned at home for a time. Later he moved to quieter rural stories, then to the wuxia epics Hero and House of Flying Daggers, and directed the opening ceremony of the 2008 Beijing Olympics.",
  "why": "Zhang thinks in color the way other directors think in dialogue. A red lantern, a vat of dye, a field of sorghum carries the whole emotional argument of a scene. Under the spectacle there is always someone small and stubborn refusing to give in.",
  "notable_films": [
    film("Red Sorghum", 1987, 91,
      "In 1920s rural China a young woman sent to marry a leprous winery owner ends up running the winery with the porter who loves her, until the Japanese invasion reaches their village.",
      "Zhang's debut as director and the film that won China its first Golden Bear. Earthy, bawdy and violent, it announced Gong Li and a new kind of Chinese cinema at the same time.",
      "Shot by Gu Changwei. Red saturates everything: wine, sorghum, the sun, the blood. The swaying sorghum field is filmed as pure physical desire.",
      ["desire", "folk myth", "resistance", "the land"]),
    film("Ju Dou", 1990, 95,
      "A young wife bought by an old, abusive dye-mill owner starts an affair with his nephew. Their son grows up inside the secret, and the household turns on itself.",
      "Co-directed with Yang Fengliang, this claustrophobic tragedy was the first Chinese film nominated for the foreign language Oscar.",
      "Gu Changwei and Yang Lun frame bolts of dyed cloth as curtains of color, with yellow and red suggesting desire and guilt.",
      ["patriarchy", "forbidden love", "guilt", "inheritance"]),
    film("Raise the Red Lantern", 1991, 125,
      "A university student becomes the fourth wife of a wealthy master in the 1920s. Each night a red lantern is lit outside the courtyard of the wife he will visit, and the women compete for it.",
      "Zhang's most controlled film and Gong Li's best performance. The master's face is almost never shown, which makes the system, not the man, the villain.",
      "Symmetrical, near-static compositions by Zhao Fei. The courtyards work like cells, and the lanterns turn privilege into a quiet threat.",
      ["power as ritual", "women as rivals", "confinement", "tradition"]),
    film("The Story of Qiu Ju", 1992, 110,
      "A pregnant peasant woman whose husband was kicked by the village chief walks, rides and argues her way up the legal system to get an apology.",
      "A complete change of style that won the Golden Lion. Gentle, funny and quietly pointed about bureaucracy.",
      "Much of it shot with hidden cameras among real villagers and city crowds, with Gong Li blending into everyday life. Close to documentary.",
      ["justice", "bureaucracy", "dignity", "persistence"]),
    film("To Live", 1994, 132,
      "A gambler loses the family fortune and lives on through civil war, the Great Leap Forward and the Cultural Revolution, holding his family together as history takes from them again and again.",
      "Zhang's most moving film, Grand Prix at Cannes and Best Actor for Ge You. It was banned in China and Zhang was barred from filmmaking for a time.",
      "Plainer than his color experiments. Shadow puppet theater runs through the film as a small, lasting thread of joy.",
      ["survival", "family", "history's cruelty", "endurance"]),
    film("Not One Less", 1999, 106,
      "A 13-year-old substitute teacher in a poor village is told to keep every pupil until the teacher returns. When one boy leaves for the city to find work, she goes after him.",
      "Golden Lion winner played entirely by non-actors using their own names. Simple, stubborn and very warm.",
      "Shot by Hou Yong in a near-documentary style, a long way from the lantern years.",
      ["rural poverty", "education", "persistence", "the city"]),
    film("The Road Home", 1999, 89,
      "A man returns to his village for his father's funeral and remembers how his parents met: a young woman who fell for the new schoolteacher and waited for him.",
      "Zhang Ziyi's first film and Zhang's most tender one. Berlin Grand Jury Prize.",
      "The present is in black and white, the remembered love story in rich color. Golden birch woods and a red jacket against the snow.",
      ["first love", "memory", "devotion", "rural life"]),
    film("Hero", 2002, 99,
      "A nameless swordsman tells the King of Qin how he killed three assassins. The King answers with his own version, and the story is retold until the truth comes out.",
      "The film that opened the era of Chinese blockbusters and became a US box office number one. The politics of unity over freedom is still argued about.",
      "Christopher Doyle shot each version of the story in its own color: red, blue, white, green. Fights happen in falling leaves and over still lakes.",
      ["unity vs. freedom", "storytelling", "sacrifice", "power"]),
    film("House of Flying Daggers", 2004, 119,
      "In the last years of the Tang dynasty, a police captain poses as a rebel to follow a blind dancer to a secret rebel group. Two men end up loving her.",
      "Zhang's most romantic wuxia film. The bamboo forest fight and the echo game are among the great set pieces of the genre.",
      "Zhao Xiaoding shoots it in greens and golds that turn white as snow falls during the final duel.",
      ["love vs. duty", "disguise", "loyalty", "fate"]),
    film("Coming Home", 2014, 111,
      "A political prisoner returns home after the Cultural Revolution to find that his wife no longer recognizes him, though she still goes to the station every month to meet him.",
      "Zhang and Gong Li together again, in a small, devastating film about memory and what the Cultural Revolution did to ordinary families.",
      "Quiet and restrained. Low light, cramped apartments, and the railway station as the place where she keeps waiting.",
      ["memory", "loss", "devotion", "the Cultural Revolution"]),
    film("Shadow", 2018, 116,
      "In the Three Kingdoms era a commander secretly trains a lookalike to take his place at court and in battle, and the double starts to want his own life.",
      "A late-career surprise that won Golden Horses for best director and visual effects. Zhang drains his famous palette almost entirely.",
      "Shot by Zhao Xiaoding to look like ink-wash painting, nearly black and white, with only skin and blood in color. The umbrella fight in the rain is unforgettable.",
      ["the double", "power", "yin and yang", "identity"]),
  ],
  "style_tags": ["visual-poetry", "epic", "political", "melodrama"],
  "start_with": {"film": "Raise the Red Lantern", "year": 1991,
                 "note": "Everything Zhang does well is here: color with meaning, Gong Li at her best, and a story about power told almost entirely through ritual and architecture."},
  "key_themes": ["women under patriarchy", "endurance of ordinary people", "color as emotion", "history pressing on families"],
  "quote": "",
  "photo_url": "https://upload.wikimedia.org/wikipedia/commons/thumb/9/90/Zhang_Yimou_from_%22Full_River_Red%22_at_Red_Carpet_of_the_Tokyo_International_Film_Festival_2023_%2853347207442%29_%28cropped%29.jpg/500px-Zhang_Yimou_from_%22Full_River_Red%22_at_Red_Carpet_of_the_Tokyo_International_Film_Festival_2023_%2853347207442%29_%28cropped%29.jpg",
  "photo_credit": {
    "author": "Dick Thomas Johnson (cropped)",
    "source": "https://commons.wikimedia.org/wiki/File:Zhang_Yimou_from_%22Full_River_Red%22_at_Red_Carpet_of_the_Tokyo_International_Film_Festival_2023_(53347207442)_(cropped).jpg",
    "license": "CC BY 2.0",
    "license_url": "https://creativecommons.org/licenses/by/2.0/"
  },
}

data = json.load(open(DATA_FILE))
if any(d['name'] == ZHANG['name'] for d in data):
    raise SystemExit('Zhang Yimou already present')
ZHANG = {"id": max(d['id'] for d in data) + 1, **ZHANG}
data.append(ZHANG)
with open(DATA_FILE, 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write('\n')
print('added id', ZHANG['id'])
