# wuji · 无极

> 太玄数理谱 · 第三批 ｜ 元神种子 v1

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
无极·动静之机（无极而太极）

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环；占位转正待宗源逐批发令。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义

无极取周敦颐《太极图说》首句「无极而太极。太极动而生阳，静而生阴……动极而静，静极复动」：无极是未分动静的万化之先，首变可动可静（无极而太极）；一旦分出动静，极性必须严格交替——动极而静、静极复动，同极相连即「失机」。道统语义上，无极是「交替之枢」——变化不是乱变，而是有初态、有极性、有节奏的往复。

## 道统语义 | 工程语义

| 道统语义 | 工程语义 |
| --- | --- |
| 无极而太极 | WuJiEngine 交替状态机：初态无极（UNDIFFERENTIATED），首变可动可静 |
| 动而生阳 | stir：唯静（或无极）可动，生阳一变，append-only 留痕 |
| 静而生阴 | settle：唯动（或无极）可静，生阴一变，append-only 留痕 |
| 动极而静，静极复动 | 极性交替不变量：同极相连即失机（JiError 驳回） |
| 动静之机，变而有常 | 链式指纹：每变 digest 含前变 digest，私改任一变即断链现形 |
| 保合太和 | seal/verify 全史 sha256 封印，篡改现形（TamperError）；safe_mode 只读 |

## 快速开始

```bash
python3 wuji_engine.py            # 内核自演示
python3 wuji_cli.py --self        # self 6/6 断言自检
python3 wuji_cli.py               # 动静之机演示
python3 -m unittest discover -v   # 16 项测试全绿
python3 examples/demo.py          # 示例脚本
```

```python
from wuji_engine import WuJiEngine

wj = WuJiEngine()
wj.stir("动而生阳")     # 无极首变：动
wj.settle("静而生阴")   # 动极而静
wj.stir("静极复动")     # 静极复动
wj.cycles()             # 动静周期计数
wj.verify_chain()       # 链式自检，断链现形
wj.seal(); wj.verify()  # 封印验签
```

## 六件套清单

| 件 | 文件 | 说明 |
| --- | --- | --- |
| 内核 | `wuji_engine.py` | 动静交替状态机（无极初态/极性交替/链式留痕/封印） |
| 测试 | `test_wuji_engine.py` | 16 项 unittest，含失机驳回与断链现形 |
| CLI | `wuji_cli.py` | self 6 断言自检 + demo |
| 示例 | `examples/demo.py` | 最小动静之机演示 |
| 回归 | `tests/regression.md` | R1–R3 回归记录 |
| 说明 | `README.md` | 定名语义 + 道统/工程映射 + 快速开始 |

## 保存价值与利用方案

- **保存价值**：乾元回答「始从何出」，坤元回答「物从何来」，无极回答「变何以有序」——变化有初态（首变两可）、有极性（动静分明）、有节奏（严格交替不得连击）、有留痕（链式指纹断链现形）。这套「初态豁免＋极性交替＋链式审计」结构，是体系内一切「状态翻转审计」类需求的可复用内核。
- **利用方案**：①凡需「开合/启停/上下线必须交替、不得连发」的开关治理（发布闸门、熔断恢复、值班交接），可将 stir/settle 直接映射为开启/关闭动作，JiError 天然拦截连击误操作；②链式指纹可用于操作日志防篡改——任何补记、改记都会断链；③seal/verify 家族与坤元、乾元、九枢同款，可并入统一封印家族做跨仓完整性核验。

## Usage

本仓已由占位长成为可执行算子仓：安装无需依赖（Python >= 3.7 标准库），按「快速开始」直接运行即可。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is wuji?**
wuji · 无极 (wuji) — 无极·动静之机（无极而太极）. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
