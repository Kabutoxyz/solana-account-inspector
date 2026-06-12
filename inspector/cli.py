#!/usr/bin/env python3
import click
from rich.console import Console
from rich.table import Table
from .fetcher import AccountFetcher
console = Console()

@click.group()
def main():
    '''Inspect Solana accounts.'''
    pass

@main.command()
@click.argument('address')
def info(address):
    '''Show account info.'''
    f = AccountFetcher()
    data = f.get_account_info(address)
    for k, v in data.items(): console.print(f'  {k}: {v}')

@main.command()
@click.argument('address')
def tokens(address):
    '''Show token holdings.'''
    f = AccountFetcher()
    tokens = f.get_token_holdings(address)
    table = Table(title='Token Holdings')
    table.add_column('Mint', style='cyan'); table.add_column('Balance', justify='right')
    for t in tokens: table.add_row(t['mint'][:12]+'...', f"{t['balance']:,.4f}")
    console.print(table)

if __name__ == '__main__': main()
