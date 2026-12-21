"""Contexto e adequação dos tutoriais do módulo 5 por público."""
import re
from ilustracao import FAIXAS

FAIXA_INICIAL = FAIXAS['Infância'][4]
ORIENTACOES = {
    'Infância': 'Adapte a linguagem, as situações, as personagens, as imagens, as regras e as formas de participação à faixa etária da infância selecionada, com mediação do facilitador.',
    'Juventude': 'Use linguagem e apresentação visual adequadas à juventude, sem infantilização. Proponha dilemas de convivência, autonomia, amizade e cooperação pertinentes à faixa selecionada; ajuste as personagens e a complexidade das escolhas.',
    'Pais': 'O público participante é formado por pais e responsáveis adultos, não por crianças. Use linguagem adulta e situações de convivência familiar, escuta, cuidado, exemplo e educação dos filhos. Adapte as personagens e os conflitos às relações familiares e à reflexão dos adultos. Acolha diferentes configurações familiares, sem culpabilizar famílias nem exigir relatos pessoais.',
}
PRIMEIRA_INFANCIA = (
    'Para bebês e crianças pequenas, simplifique a estrutura: proponha experiências breves, '
    'concretas e mediadas por adultos. Não exija leitura, escrita, regras complexas ou '
    'manipulação de peças pequenas. Substitua materiais e ações por alternativas seguras '
    'e adequadas ao desenvolvimento, com observação de sinais de interesse e desconforto.'
)
COMUM = (
    'As instruções de adequação ao público prevalecem sobre os exemplos e as exigências '
    'de leitura, escrita, duração ou complexidade da proposta abaixo. Ajuste esses aspectos '
    'quando necessário, explique brevemente a adaptação e preserve a finalidade pedagógica '
    'e o tipo de material. Mantenha participação voluntária, acessibilidade e alternativas '
    'de expressão, sem solicitar dados pessoais ou relatos íntimos.'
)

def base_sem_publico(texto):
    """Retira o contexto fixo sem perder tema, objetivo ou instruções do recurso."""
    texto = re.sub(
        r'^Escreva em português do Brasil\. Contexto(?: editável)?: '
        r'(?:encontro de Evangelização Espírita com|evangelização espírita de) '
        r'12 crianças de 7 a 9 anos; ', '', texto
    )
    texto = re.sub(r'\bcrianças\b', 'participantes', texto)
    texto = re.sub(r'\bcriança\b', 'participante', texto)
    return texto[0].upper() + texto[1:]

def contexto_inicial(base):
    return (
        'Escreva em português do Brasil. Encontro de Evangelização Espírita com 12 participantes. '
        'Público: Infância; faixa etária: ' + FAIXA_INICIAL + '.\n\n'
        + ORIENTACOES['Infância'] + '\n\n' + COMUM + '\n\n' + base
    )

NOTA = (
    'Os exemplos, materiais e tempos deste tutorial são referências para adaptação ao '
    'público escolhido. Revise a linguagem, as situações e as condições de participação '
    'antes de aplicar a atividade.'
)
