import requests
SOLANA_RPC = 'https://api.mainnet-beta.solana.com'
class AccountFetcher:
    def __init__(self): self.session = requests.Session()
    def _rpc(self, method, params=None):
        resp = self.session.post(SOLANA_RPC, json={'jsonrpc':'2.0','id':1,'method':method,'params':params or[]}, timeout=15)
        return resp.json().get('result', {})
    def get_account_info(self, address):
        data = self._rpc('getAccountInfo', [address, {'encoding':'jsonParsed'}])
        acc = data.get('value', {})
        return {'balance_sol': acc.get('lamports',0)/1e9, 'owner': acc.get('owner',''), 'executable': acc.get('executable',False)}
    def get_token_holdings(self, address):
        data = self._rpc('getTokenAccountsByOwner', [address, {'programId':'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA'}, {'encoding':'jsonParsed'}])
        tokens = []
        for acc in data.get('value',[]):
            info = acc.get('account',{}).get('data',{}).get('parsed',{}).get('info',{})
            ta = info.get('tokenAmount',{})
            bal = float(ta.get('uiAmountString',0))
            if bal > 0: tokens.append({'mint':info.get('mint',''), 'balance':bal, 'decimals':ta.get('decimals',0)})
        return tokens
