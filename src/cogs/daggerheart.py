from __future__ import annotations

from discord.ext import commands

from src.core.parser import parse_dice_expression, parse_duality_args, parse_repeated_roll
from src.core.roller import roll_expression, roll_repeated_expression
from src.systems.daggerheart import roll_duality
from src.ui.embeds import (
    build_duality_embed,
    build_help_embed,
    build_repeated_roll_embed,
    build_standard_roll_embed,
)


class DaggerheartCommands(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @commands.command(name="ping")
    async def ping(self, ctx: commands.Context) -> None:
        latency_ms = round(self.bot.latency * 1000)
        await ctx.send(f"🏓 Pong! {latency_ms}ms")

    @commands.command(name="r", aliases=["roll", "rolar"])
    async def roll_standard(self, ctx: commands.Context, *, expression: str) -> None:
        repeated = parse_repeated_roll(expression)
        if repeated is not None:
            result = roll_repeated_expression(repeated)
            embed = build_repeated_roll_embed(result, ctx.author.display_name)
            await ctx.send(embed=embed)
            return

        parsed = parse_dice_expression(expression)
        if parsed is None or not parsed.has_dice:
            await ctx.send(
                "❌ Formato inválido.\n"
                "Exemplos:\n"
                "`!r 2d6`\n"
                "`!r 2d6+1d10`\n"
                "`!r 1d20 + 2d6 - 1d4 + 5`\n"
                "`!r 2#2d20+1`"
            )
            return

        result = roll_expression(parsed)
        embed = build_standard_roll_embed(result, ctx.author.display_name)
        await ctx.send(embed=embed)

    @commands.command(name="d", aliases=["dual", "dualidade"])
    async def duality(self, ctx: commands.Context, *args: str) -> None:
        parsed = parse_duality_args(args)
        if parsed is None:
            await ctx.send(
                "❌ Formato inválido para dualidade.\n"
                "Exemplos:\n"
                "`!d`\n"
                "`!d d20`\n"
                "`!d +1d6 -2`\n"
                "`!d d20 +1d6 +3`"
            )
            return

        result = roll_duality(parsed.hope_die_faces, parsed.expression)
        embed = build_duality_embed(result, ctx.author.display_name)
        await ctx.send(embed=embed)

    @commands.command(name="ajuda", aliases=["help"])
    async def help_command(self, ctx: commands.Context) -> None:
        prefix = ctx.clean_prefix
        embed = build_help_embed(prefix)
        embed.set_footer(text=f"Solicitado por {ctx.author.display_name}")
        await ctx.send(embed=embed)


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(DaggerheartCommands(bot))
