#18day-1

#patrones en datos
import re

def talent(cadena):
    return re.findall('talent', cadena, re.I)

texto = """
Talent is not everything. Maria has a talent for music,
and her brother has many talents too. He is a very talented painter.
At the TALENT show, the judges said: "What a talent!"
Some people hide their talent, others show it.
A talentless singer can improve with practice, because talent grows.
The company Talentum is looking for new talent.
Contact: talent@example.com or visit www.talent-hub.com
"""

print(talent(texto))