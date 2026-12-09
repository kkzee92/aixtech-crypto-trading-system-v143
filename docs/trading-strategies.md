# Trading Strategies (v143)

Paper-only multi-factor adaptive signals per asset class.

## Indicators Used
- RSI, MACD, Bollinger, Stochastic, Williams %R, ADX, ATR, VWAP
- Supertrend, CCI, Ichimoku, Keltner, OBV, Klinger, Awesome Oscillator, Force Index
- TSI, CMF, HMA, Aroon, TRIX, MFI, ROC, StochRSI, Vortex
- Elder Ray, Chaikin, EMV (Ease of Movement) proxy, Pivot Points proxy
- Multi-horizon ROC (5/12/20 period consensus)
- Entropy, volume, on-chain and funding proxies

## Asset Class Adaptation
Weights and thresholds adapt based on asset class (major, high_vol, stable, perp, defi, large_alt) and detected regime (trend strength, multi-horizon agreement, entropy, volatility).

## Risk Gates
Signals are subject to adaptive thresholds and can be vetoed by advanced anomaly detection (multi-stat, correlation, autocorrelation, velocity). Circuit breakers and rate limiting protect against issues.

## Output
Signals include bias, score, regime, size_factor, key biases (including EMV, multi-horizon), and vol. All paper-only; no execution.
