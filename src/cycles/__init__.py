# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
"""Causal wavelet / spectral cycle-timing engine.

Research and signal-timing only. Every public function is a pure function of a
trailing window: no stage may read a sample newer than the bar being evaluated.
"""
