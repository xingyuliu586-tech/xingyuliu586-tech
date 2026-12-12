<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/october-dark.svg">
  <img width="100%" src="./assets/october-light.svg" alt="October · Machine Learning / Deep Learning">
</picture>

## 你好，我是 October 👋

我正在学习 **机器学习与深度学习**，尤其好奇模型怎样把文字、语音和画面结合起来，判断一个人的情绪。做数学建模时，我把这个问题做成了可以动手试的实验。平时我也用 Godot 做游戏。

### 多模态学习 ｜ [TriSense Studio](https://github.com/xingyuliu586-tech/trisense-studio)

**同一段话，去掉声音，模型还会给出相同的判断吗？**

在分析工作台里使用合成样例或导入兼容的 NPZ 特征，先保留全部输入，再模拟语音缺失。对比两次的情感概率和强度，还可以用 Shapley 值查看三种输入各自的贡献。

[**打开在线工作台 ↗**](https://xingyuliu586-tech.github.io/trisense-studio/)　·　[查看实验与源码](https://github.com/xingyuliu586-tech/trisense-studio#研究结果与边界)

[![TriSense Studio 分析工作台](https://raw.githubusercontent.com/xingyuliu586-tech/trisense-studio/main/docs/screenshots/workspace.png)](https://xingyuliu586-tech.github.io/trisense-studio/)

<details>
<summary>展开查看四种模型与验证结果</summary>

对比了 MLP、BiGRU、Transformer 和 MaskedFusionNet。训练集有 3,395 条样本，内部验证集有 728 条。

| Q2 集成模型 | Macro-F1 | 准确率 | MAE | Pearson |
| --- | ---: | ---: | ---: | ---: |
| 内部验证集 | 0.6158 | 63.74% | 0.5803 | 0.6612 |

验证集参与了早停、模型选择和集成权重调整。以上结果仅反映内部验证表现。

![四种模型的实验对比](https://raw.githubusercontent.com/xingyuliu586-tech/trisense-studio/main/docs/screenshots/experiments.png)

</details>

### 技术与学习方向

**项目中用过**　Python · PyTorch · FastAPI · JavaScript · Godot · Git

<img src="./assets/python.svg" width="42" alt="Python">　<img src="./assets/pytorch.svg" width="42" alt="PyTorch">　<img src="./assets/fastapi.svg" width="42" alt="FastAPI">　<img src="./assets/javascript.svg" width="42" alt="JavaScript">　<img src="./assets/godot.svg" width="42" alt="Godot">　<img src="./assets/git.svg" width="42" alt="Git">

**接下来想深入**　用 NumPy 和 scikit-learn 练习数据处理、建立基准模型，再和深度学习模型对比。

<img src="./assets/numpy.svg" width="42" alt="NumPy">　<img src="./assets/scikitlearn.svg" width="58" alt="scikit-learn">

### 游戏作品 ｜ Godot

| [梗斗竞技场](https://github.com/xingyuliu586-tech/gengdou-arena) | [钢铁突围：前线行动](https://github.com/xingyuliu586-tech/steel-breakout-frontline) |
| :--- | :--- |
| [![奶蛙对阵牛来](https://raw.githubusercontent.com/xingyuliu586-tech/gengdou-arena/main/docs/images/battle.jpg)](https://xingyuliu586-tech.github.io/gengdou-arena/) | [![钢铁突围主菜单](https://raw.githubusercontent.com/xingyuliu586-tech/steel-breakout-frontline/main/docs/images/menu.png)](https://xingyuliu586-tech.github.io/steel-breakout-frontline/) |
| 四名角色的街机格斗，选一位上擂台。 | 我的第一款游戏，像素横版射击，双关卡。 |
| [在线试玩 ↗](https://xingyuliu586-tech.github.io/gengdou-arena/) · [源码](https://github.com/xingyuliu586-tech/gengdou-arena) | [在线试玩 ↗](https://xingyuliu586-tech.github.io/steel-breakout-frontline/) · [Windows 版](https://github.com/xingyuliu586-tech/steel-breakout-frontline/releases/tag/v0.1.0) |

### GitHub 活动

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg">
  <img width="100%" src="./assets/activity-light.svg" alt="最近 365 天的贡献城市、活跃天数、公开仓库数、星标和语言分布">
</picture>

每栋楼代表一天，越高表示当天贡献越多。语言占比按自有公开项目的代码字节数统计，排除 Fork 和个人主页仓库。

[浏览全部仓库 →](https://github.com/xingyuliu586-tech?tab=repositories)
