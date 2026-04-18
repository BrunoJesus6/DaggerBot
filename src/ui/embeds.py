from __future__ import annotations

import discord

from src.core.models import DiceRollResult, DualityRollResult, RepeatedRollResult


def _signed_term_label(quantity: int, faces: int, sign: int) -> str:
    signal = "+" if sign > 0 else "-"
    return f"{signal}{quantity}d{faces}"


def _format_group_summary(result: DiceRollResult) -> str:
    parts: list[str] = []

    for index, term in enumerate(result.terms):
        if term.sign < 0:
            parts.append(f"-{term.rolls}")
        elif index == 0:
            parts.append(str(term.rolls))
        else:
            parts.append(f"+ {term.rolls}")

    if result.modifier > 0:
        parts.append(f"+ {result.modifier}")
    elif result.modifier < 0:
        parts.append(f"- {abs(result.modifier)}")

    return " ".join(parts)


def _format_expression_summary(result: RepeatedRollResult) -> str:
    parts: list[str] = []

    for index, term in enumerate(result.expression.dice_terms):
        label = f"{term.quantity}d{term.faces}"
        if term.sign < 0:
            parts.append(f"-{label}")
        elif index == 0:
            parts.append(label)
        else:
            parts.append(f"+{label}")

    if result.expression.modifier > 0:
        parts.append(f"+{result.expression.modifier}")
    elif result.expression.modifier < 0:
        parts.append(f"-{abs(result.expression.modifier)}")

    return " ".join(parts)


def build_standard_roll_embed(result: DiceRollResult, author_name: str) -> discord.Embed:
    embed = discord.Embed(title="🎲 Rolagem de Dados", color=discord.Color.purple())

    if result.terms:
        details = []
        for term in result.terms:
            label = _signed_term_label(term.quantity, term.faces, term.sign)
            details.append(f"{label}: {term.rolls} → {term.subtotal}")

        embed.add_field(name="Detalhes", value="\n".join(details), inline=False)

    if result.modifier != 0:
        embed.add_field(name="Modificador", value=str(result.modifier), inline=True)

    embed.add_field(name="Total", value=str(result.total), inline=False)
    embed.set_footer(text=f"Rolado por {author_name}")
    return embed


def build_repeated_roll_embed(result: RepeatedRollResult, author_name: str) -> discord.Embed:
    embed = discord.Embed(title="🎲 Rolagem Agrupada", color=discord.Color.purple())

    details = []
    for group in result.groups:
        summary = _format_group_summary(group.result)
        detail = f"Grupo {group.index}: {summary} = {group.result.total}"
        if group.result.total == result.best_total:
            detail += " <- maior total"
        details.append(detail)

    embed.description = f"{result.repetitions} grupos de {_format_expression_summary(result)}."
    embed.add_field(name="Resultados", value="\n".join(details), inline=False)
    embed.add_field(name="Melhor Total", value=str(result.best_total), inline=False)
    embed.set_footer(text=f"Rolado por {author_name}")
    return embed


def build_duality_embed(result: DualityRollResult, author_name: str) -> discord.Embed:
    color_map = {
        "Esperança": discord.Color.blue(),
        "Medo": discord.Color.red(),
        "Crítico": discord.Color.gold(),
    }

    description_map = {
        "Esperança": "A Esperança dominou a rolagem.",
        "Medo": "O Medo tomou a cena.",
        "Crítico": "Esperança e Medo colidiram com a mesma força.",
    }

    embed = discord.Embed(
        title="⚖️ Rolagem de Dualidade",
        description=f"**Resultado:** {result.outcome}\n{description_map[result.outcome]}",
        color=color_map[result.outcome],
    )

    embed.add_field(name=f"Esperança (d{result.hope_die_faces})", value=str(result.hope_roll), inline=True)
    embed.add_field(name="Medo (d12)", value=str(result.fear_roll), inline=True)
    embed.add_field(name="Soma Base", value=str(result.base_total), inline=False)

    if result.extras and result.extras.terms:
        details = []
        for term in result.extras.terms:
            label = _signed_term_label(term.quantity, term.faces, term.sign)
            details.append(f"{label}: {term.rolls} → {term.subtotal}")
        embed.add_field(name="Dados Extras", value="\n".join(details), inline=False)

    if result.modifier != 0:
        embed.add_field(name="Modificador", value=str(result.modifier), inline=True)

    embed.add_field(name="Total Final", value=str(result.total), inline=False)
    embed.set_footer(text=f"Rolado por {author_name}")
    return embed


def build_help_embed(prefix: str) -> discord.Embed:
    embed = discord.Embed(title="📘 Ajuda — Daggerheart Bot", color=discord.Color.green())
    embed.description = (
        "Bot focado em rolagens de Daggerheart e dados tradicionais.\n\n"
        f"`{prefix}d` — Rolagem de Dualidade\n"
        f"`{prefix}r` — Rolagem de dados tradicional\n"
        f"`{prefix}ping` — Teste de latência\n"
        f"`{prefix}ajuda` — Mostra esta mensagem\n\n"
        "**Exemplos:**\n"
        f"`{prefix}d`\n"
        f"`{prefix}d d20`\n"
        f"`{prefix}d d20 +1d6 +2`\n"
        f"`{prefix}r 2d6 + 1d8 + 3`\n"
        f"`{prefix}r 2#2d20+1`"
    )
    return embed
