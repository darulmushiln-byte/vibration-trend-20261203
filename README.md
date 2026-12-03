# Vibration Trend Classification and Onset Estimation

[![License: 0BSD](https://img.shields.io/badge/License-0BSD-blue.svg)](https://github.com/darulmushiln-byte/vibration-trend-20261203/blob/main/LICENSE)
[![Python 3](https://img.shields.io/badge/Python-3-blue.svg)](https://github.com/darulmushiln-byte/vibration-trend-20261203)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-orange.svg)](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08)

A make.fun bounty entry: a single self-contained Python program (standard library only, no dependencies) that reads a vibration time series, classifies its trend, and estimates the onset time. It was built for the [Vibration Trend Classification and Onset Estimation](https://make.fun/bounty/u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08) competition.

## How it works

The classifier (`main.py`, 1,458 bytes) uses window medians and adaptive threshold ratios to find the onset of a change, then labels the trend as `sustained_rise`, `step_stable`, `spike_recovery`, `no_change`, or `insufficient_data`.

## Usage

```sh
python3 main.py
```

- Input: JSON files in the input directory (default `/input`, overridable with `MAKEFUN_INPUT_DIR`). Each file holds `timestamps` and `values` arrays.
- Output: one `.out` file per input case in the output directory (default `/output`, overridable with `MAKEFUN_OUTPUT_DIR`), containing `{"label": ..., "onset_time": ...}` as JSON.

## Verified results

- Dev set (kit's official checker): **8/8**
- Synthetic suite (300 cases): **264/300**
- Rule A/B/C suite: **54/54**
- Fuzz: **200/200**
- Grader simulation (clean-room copy): **8/8**
- Compressed size: **~1,007 B**

## License

0BSD (`SPDX-License-Identifier: 0BSD`) — see [LICENSE](LICENSE).
