import vectorbt as vbt

import pandas as pd

def ma_strategy(
        ticker:str,
        ma_short:int = 9,
        ma_long:int = 72
) -> pd.DataFrame:
    """
    tranding strategy using moving average.

    Args:
        ticker(str): ticker name.
        ma_short (int): short moving average. default is 9.
        ma_long (int):long moving average.default is 72.
    """

    price = (vbt.YFData
            .download(ticker)
            .get('Close') 
    )

    mas =vbt.MA.run(price, window=ma_short)
    mal =vbt.MA.run(price, window= ma_long)

    entries = mas.ma_crossed_above(mal)
    exits = mas.ma_crossed_below(mal)

    portfolio = vbt.Portfolio.from_signals (
        close = price,
        entries = entries,
        exits = exits, 
        init_cash =10.000, 
        fees = 0.001,
        slippage = 0.001
    )
    
    df = (
        portfolio
        .stats()
        .to_frame('value')
    )

    return df
