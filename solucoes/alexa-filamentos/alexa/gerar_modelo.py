#!/usr/bin/env python3
"""Gera alexa/modelo_ptBR_v1_0.json — modelo de voz da skill "minha fábrica".

HA205 — Alexa e filamentos · V1.0 · 19/11/2026
Uso: python3 alexa/gerar_modelo.py   (reescreve o JSON ao lado deste arquivo)

O modelo tem uma intent própria (RegistrarRoloIntent) com três slots
AMAZON.NUMBER: rolo, impressora e slot. A gestão de diálogo é delegada à
Alexa: se faltar um campo, ela pergunta só por ele; impressora fora de 1–5
ou slot fora de 1–4 (inclusive "externo") geram nova pergunta.
Para mudar o nome falado, edite INVOCACAO e gere de novo.
"""
import itertools
import json
import os

VERSAO = "1.0"
INVOCACAO = "minha fábrica"

# Verbos no imperativo/presente (comando direto ou "... usando minha fábrica")
VERBOS = [
    "configure", "configura", "defina", "define", "escreva", "escreve",
    "registre", "registra", "coloque", "coloca", "troque", "troca",
    "grave", "grava", "salve", "salva", "atribua", "atribui",
    "põe", "ponha", "bota", "cadastre", "cadastra", "muda", "mude",
]
# Infinitivo: "peça para minha fábrica configurar ..."
VERBOS_INF = [
    "configurar", "definir", "escrever", "registrar", "colocar", "trocar",
    "gravar", "salvar", "atribuir", "pôr", "botar", "cadastrar", "mudar",
]
# Passado: "coloquei o rolo 34 ..."
VERBOS_PASS = ["coloquei", "troquei", "botei", "pus", "registrei", "instalei"]

ROLO = ["o rolo", "o carretel", "o id", "o spool", "o filamento", "o i. d."]
ROLO_NU = ["rolo", "carretel", "id", "spool", "filamento"]
POS = ["no slot", "na posição", "no ams", "no a. m. s.", "na bandeja", "na ferramenta"]
POS_NU = ["slot", "posição", "ams", "a. m. s.", "bandeja", "ferramenta"]
IMP = ["da impressora", "na impressora"]


def completas(verbo, rolo, pos, imp):
    return [
        f"{verbo} {rolo} {{rolo}} {pos} {{slot}} {imp} {{impressora}}",
        f"{verbo} {rolo} {{rolo}} na impressora {{impressora}} {pos} {{slot}}",
        f"{verbo} {pos} {{slot}} {imp} {{impressora}} {rolo} {{rolo}}",
        f"{verbo} na impressora {{impressora}} {pos} {{slot}} {rolo} {{rolo}}",
    ]


def gerar_amostras():
    a = []
    ciclo_rolo = itertools.cycle(ROLO)
    ciclo_pos = itertools.cycle(POS)
    ciclo_imp = itertools.cycle(IMP)
    # Cada verbo aparece com todas as variações de rolo e de posição.
    for v in VERBOS + VERBOS_INF + VERBOS_PASS:
        for r in ROLO:
            a.append(completas(v, r, next(ciclo_pos), next(ciclo_imp))[0])
        for p in POS:
            a.append(completas(v, next(ciclo_rolo), p, next(ciclo_imp))[1])
        a.append(completas(v, next(ciclo_rolo), next(ciclo_pos), next(ciclo_imp))[2])
        a.append(completas(v, next(ciclo_rolo), next(ciclo_pos), next(ciclo_imp))[3])
        # Parciais: a Alexa pergunta o que faltar.
        a.append(f"{v} {next(ciclo_rolo)} {{rolo}}")
        a.append(f"{v} {next(ciclo_rolo)} {{rolo}} na impressora {{impressora}}")
        a.append(f"{v} {next(ciclo_rolo)} {{rolo}} {next(ciclo_pos)} {{slot}}")
        a.append(f"{v} {next(ciclo_pos)} {{slot}} da impressora {{impressora}}")
    # Sem verbo: "id 34 no slot 4 da impressora 3"
    for r in ROLO_NU:
        for p in POS:
            a.append(f"{r} {{rolo}} {p} {{slot}} da impressora {{impressora}}")
        a.append(f"{r} {{rolo}} na impressora {{impressora}}")
        a.append(f"{r} {{rolo}} {next(ciclo_pos)} {{slot}}")
        a.append(f"{r} {{rolo}}")
    for p in POS_NU:
        a.append(f"impressora {{impressora}} {p} {{slot}} rolo {{rolo}}")
        a.append(f"{p} {{slot}} da impressora {{impressora}} {next(ciclo_rolo)} {{rolo}}")
        a.append(f"{p} {{slot}} da impressora {{impressora}} com {next(ciclo_rolo)} {{rolo}}")
    # Formas com "com": "configure o slot 4 da impressora 3 com o rolo 34"
    for v in ["configure", "configura", "defina", "define", "carregue", "carrega", "abasteça"]:
        a.append(f"{v} {next(ciclo_pos).replace('no ', 'o ').replace('na ', 'a ')} {{slot}} da impressora {{impressora}} com {next(ciclo_rolo)} {{rolo}}")
        a.append(f"{v} a impressora {{impressora}} {next(ciclo_pos)} {{slot}} com {next(ciclo_rolo)} {{rolo}}")
    # Remove duplicatas preservando ordem e espaços duplos.
    vistos, saida = set(), []
    for s in a:
        s = " ".join(s.split())
        if s not in vistos:
            vistos.add(s)
            saida.append(s)
    return saida


def prompt(pid, textos):
    return {"id": pid, "variations": [{"type": "PlainText", "value": t} for t in textos]}


def modelo():
    amostras = gerar_amostras()
    return {
        "interactionModel": {
            "languageModel": {
                "invocationName": INVOCACAO,
                "intents": [
                    {"name": "AMAZON.CancelIntent", "samples": ["cancela", "cancelar", "esquece", "deixa pra lá"]},
                    {"name": "AMAZON.HelpIntent", "samples": ["ajuda", "como funciona", "o que eu posso falar"]},
                    {"name": "AMAZON.StopIntent", "samples": ["para", "parar", "sair"]},
                    {"name": "AMAZON.NavigateHomeIntent", "samples": []},
                    {"name": "AMAZON.FallbackIntent", "samples": []},
                    {
                        "name": "RegistrarRoloIntent",
                        "slots": [
                            {"name": "rolo", "type": "AMAZON.NUMBER",
                             "samples": ["{rolo}", "rolo {rolo}", "o rolo {rolo}", "id {rolo}",
                                         "o id {rolo}", "carretel {rolo}", "spool {rolo}", "é o {rolo}"]},
                            {"name": "impressora", "type": "AMAZON.NUMBER",
                             "samples": ["{impressora}", "impressora {impressora}", "na impressora {impressora}",
                                         "a impressora {impressora}", "da impressora {impressora}"]},
                            {"name": "slot", "type": "AMAZON.NUMBER",
                             "samples": ["{slot}", "slot {slot}", "no slot {slot}", "posição {slot}",
                                         "na posição {slot}", "ams {slot}", "no ams {slot}", "bandeja {slot}"]},
                        ],
                        "samples": amostras,
                    },
                ],
                "types": [],
            },
            "dialog": {
                "intents": [
                    {
                        "name": "RegistrarRoloIntent",
                        "delegationStrategy": "ALWAYS",
                        "confirmationRequired": False,
                        "prompts": {},
                        "slots": [
                            {"name": "rolo", "type": "AMAZON.NUMBER", "elicitationRequired": True,
                             "confirmationRequired": False,
                             "prompts": {"elicitation": "Elicit.Slot.rolo"},
                             "validations": [{"type": "isGreaterThan", "prompt": "Slot.Validation.rolo", "value": "0"}]},
                            {"name": "impressora", "type": "AMAZON.NUMBER", "elicitationRequired": True,
                             "confirmationRequired": False,
                             "prompts": {"elicitation": "Elicit.Slot.impressora"},
                             "validations": [{"type": "isInSet", "prompt": "Slot.Validation.impressora",
                                              "values": ["1", "2", "3", "4", "5"]}]},
                            {"name": "slot", "type": "AMAZON.NUMBER", "elicitationRequired": True,
                             "confirmationRequired": False,
                             "prompts": {"elicitation": "Elicit.Slot.slot"},
                             "validations": [{"type": "isInSet", "prompt": "Slot.Validation.slot",
                                              "values": ["1", "2", "3", "4"]}]},
                        ],
                    }
                ],
                "delegationStrategy": "ALWAYS",
            },
            "prompts": [
                prompt("Elicit.Slot.rolo", ["Qual o número do rolo?"]),
                prompt("Elicit.Slot.impressora", ["Em qual impressora? De 1 a 5."]),
                prompt("Elicit.Slot.slot", ["Em qual slot da impressora {impressora}? De 1 a 4."]),
                prompt("Slot.Validation.rolo", ["Não entendi o número do rolo. Qual é?"]),
                prompt("Slot.Validation.impressora", ["Só existem as impressoras de 1 a 5. Qual impressora?"]),
                prompt("Slot.Validation.slot", ["Só aceito os slots de 1 a 4. Qual slot?"]),
            ],
        }
    }


if __name__ == "__main__":
    destino = os.path.join(os.path.dirname(os.path.abspath(__file__)), "modelo_ptBR_v1_0.json")
    m = modelo()
    with open(destino, "w", encoding="utf-8") as fh:
        json.dump(m, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    n = len(m["interactionModel"]["languageModel"]["intents"][-1]["samples"])
    print(f"{destino}: {n} frases de exemplo")
