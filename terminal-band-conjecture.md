# 筛到最后一层，素数还剩多少？

## 素数模式的末端因子分布猜想

### Terminal-Band Distribution Conjecture for Prime-Pattern Systems

薛涵 · Astra 协助推导、计算与撰稿 · 2027-01-02 · 公开预印本 v0.1

**性质。** 本文提出候选猜想，给出有限恒等式、一个基于素数定理的平均基准和条件推论。本文不证明朗道四问，不主张首次提出，也未经同行评审或形式化验证；所有条件性推论均明确以所列猜想为前提。

### 摘要

令整数沿若干多项式同时取值。先剔除有小素因子的行以及平方值，筛到每个值自身的立方根。留下来的每一格不是素数，就是两个不同素数的乘积。若后一种情形出现，记录较小因子在对数尺度上的位置。我们猜想：在明确指定的模式族中，**即使只观察全行都幸存的行，单格的因子位置仍服从同一条分布律**。它预测半素数落入每个固定子带的比例，而不要求列之间相互独立。

这个猜想把三个问题分开：有多少行进入最后一层？其中有多少格是半素数？它们在什么尺度出现？第三问可以先做有号检验；若只回答第三问，则连一个素数也不能保证。

### Abstract

For integers taking values in finitely many polynomial patterns, remove rows containing a small prime factor and remove square values, sieving each cell up to its own cube root. Every surviving cell is then either prime or a product of two distinct primes. We propose a terminal-band distribution conjecture for the position of the smaller factor of the surviving semiprimes on a logarithmic scale. The conjecture separates capacity of surviving rows from the distribution of the coarse cells and does not assume independence between columns. Under its two stated hypotheses it would imply corresponding infinitude or eventual pointwise statements for several classical prime-pattern problems. We also give an unconditional average benchmark from the prime number theorem and a reproducible finite enumeration. This is a conjecture paper; it contains no proof of the four classical problems and no novelty claim.

## 1　从一格开始

记 $P(m)=1_{m\text{ 为素数}}$， $p^-(m)$ 是 $m\ge2$ 的最小素因子。固定 $1/3\le a<1/2$，定义

$$
R_a(m)=1_{p^-(m)>m^a}\thinspace 1_{m\text{ 不是完全平方数}},\qquad B_a(m)=R_a(m)-P(m).
$$

**有限事实。** 若一个幸存值有三个或更多按重数计算的素因子，则其乘积大于 $m^{3a}\ge m$，矛盾。故 $B_a$ 恰好指示 $m=qr$、 $q<r$ 均素且 $q>m^a$。特别是 $a=1/3$ 时， $q^3>qr$ 等价于 $r<q^2$，正是此前有号卷积中的粗权 $B$。剔除平方是定义的一部分，不能在短窗中不经估计便忽略。

在 $B_a(m)=1$ 时记 $u(m)=\log q/\log m$。对 $a\le b<d\le1/2$，用 $B_{b,d}$ 表示 $b<u(m)\le d$ 的半素数指示。设

$$
L(b,d)=\int_b^d\frac{du}{u(1-u)}=\log\frac{d(1-b)}{b(1-d)},\qquad c_a=L(a,1/2)=\log\frac{1-a}{a}.
$$

**为什么是这条曲线？** 在 $m\asymp x$ 的长窗中，先选 $q\approx x^u$，再数 $r\approx x/q$。素数倒数质量给出 $du/u$，另一素数的密度给出 $1/((1-u)\log x)$。相对于素数本身，半素数的质量就是二者相乘再去掉 $1/\log x$。立方根筛口的 $c_a=\log 2$ 因而有具体含义。

## 2　先约定哪些窗口可以比较

在整数区间 $I$ 取 $M=\mathrm{card}(I)\to\infty$，一行的值为 $m_i=f_i(n)\ge2$，列数 $k$ 固定。先提出两个版本，不对任意移动系数作无条件外推。

**固定族 F。** 固定一组次数至少一、正首项、在 $\mathbb Z[t]$ 中本原不可约、两两非有理数倍的整系数多项式。每个素数 $p$ 都存在一个模 $p$ 的类使乘积不为零。取 $M\le n<2M$；误差允许依赖整组多项式。

**移动族 W。** 仅列入下列两个逐点族。哥德巴赫取每个充分大的偶数 $N$， $m_1=n,m_2=N-n$， $\lceil N/4\rceil\le n\le\lfloor3N/4\rfloor$。勒让德取每个充分大的整数 $s$， $m_1=s^2+n$， $1\le n\le2s$。极限分别遍历全部偶数和全部整数，不许丢弃零密度例外。前者模二两根重合，奇素数处至多两根；后者每个模数为素数时恰一根。两族均局部容许。

这里刻意以自变量行数 $M$ 而非值域高度为尺度。例如固定三次多项式在该窗口的高度约为 $M^3$，不能套用要求窗长至少为高度平方根一半的原 UPP。反过来，本稿也不覆盖原 UPP 的全部移动族。

## 3　猜想：容量与末端分布

令 $\mathcal R=\lbrace n\in I:\prod_i R_a(m_i)=1\rbrace$， $R=\mathrm{card}(\mathcal R)$。在这个**同一个**样本中定义

$$
T_i(b,d)=\sum_{n\in\mathcal R}B_{b,d}(m_i),\qquad A=\sum_{n\in I}\prod_i P(m_i).
$$

**末端因子分布猜想（Terminal-Band Distribution, TBD）。** 对 F 或 W 中任一指定族，每个固定 $a\in[1/3,1/2)$ 同时满足：

1. **容量 C**： $R=M(\log M)^{-k+o(1)}$。这里以及下文的对数指数写法，均指对每个固定 $\varepsilon>0$，最终夹在 $M/(\log M)^{k+\varepsilon}$ 和 $M/(\log M)^{k-\varepsilon}$ 之间。
2. **分带 S**：对每一列和每个固定 $a\le b<d\le1/2$，

$$
\boxed{\quad T_i(b,d)/R\longrightarrow L(b,d)/(1+c_a).\quad}
$$

允许 $d=1/2$ 是实质要求。若只控制远离端点的紧子区间，可能有质量挤向两个端点。这里不要求对随 $M$ 缩小的频带一致。也不把不同列当作独立抽样。

工程上可先只检验 $a=1/3$，带界取 $2/5$。低带和高带的预测分别是 $\log(4/3)/(1+\log2)$ 与 $\log(3/2)/(1+\log2)$，约为 0.16991 和 0.23947。两个数的分母都包含素数那一份质量。

## 4　条件推论与逻辑代价

每个不是全素数的幸存行至少有一个半素数格。故

$$
R-\sum_i T_i(a,1/2)\le A\le R.
$$

代入 S 得 $A\ge (1-kc_a/(1+c_a)+o(1))R$。对 $k=1,2$ 取 $a=1/3$ 即有正余量；更一般地可取 $a=k/(2k+1)$，此时 $c_a=\log(1+1/k)<1/k$。这里只为每个固定 $k$ 选一次筛口。于是 C 与 S 条件下

$$
A=M(\log M)^{-k+o(1)}.
$$

| 实例 | 代入 | 若猜想成立 |
|---|---|---|
| 孪生素数 | F： $n,n+2$ | 无穷多对，每个充分大二进窗均有 |
| 朗道二次问题 | F： $n^2+1$ | 无穷多个素值 |
| 强哥德巴赫 | W： $n,N-n$ | 每个充分大偶数有中央区间表示 |
| 勒让德 | W： $s^2+n$ | 每个充分大相邻平方开区间有素数 |
| 索菲·热尔曼 | F： $n,2n+1$ | 无穷多对 |
| Bunyakovsky、Dickson、Schinzel H | F：相应固定容许系统 | 各自的无穷性结论 |

固定容许星座也是 F 的线性例子。要得到波利尼亚克式的**相邻**素数间距 $h$（固定正偶数），对 $1\le j<h$ 分别取互异素数 $p_j>h$，用 CRT 选 $b\equiv-j\pmod{p_j}$，令 $Q=\prod p_j$。两端 $Qt+b,Qt+b+h$ 在每个 $p_j$ 处均为单位；其余奇素数至多禁两类，模二仅禁一类，且两端本原。应用 F 后，中间每项都被对应 $p_j$ 整除且最终大于它。因此这一步需要额外的固定同余构造。

**没有得到什么？** 没有奇异级数的精确主项，没有有效阈值，没有哥德巴赫或勒让德的有限前缀。也没有从固定多项式的结论偷换出 W。强度随 $a$ 靠近 $1/2$ 而转移到容量问题：不能把 C 当成已由小素数筛解决的引理。

## 5　为什么这与此前的比较性 Goldbach 正好相接

在 W 的中央对称窗口， $a=1/3$。记 $G,J,H$ 为该窗口内 $P\times P,P\times B,B\times B$ 的行数。反射对称给出 $B\times P=J$。所以

$$
R=G+2J+H,\qquad T_1=T_2=J+H,\qquad R-T_1-T_2=G-H.
$$

这里 $T_i$ 表示全带。因而「平均每行少于一个半素数」**恰好就是** $G>H$。这是此前比较性密度一路线的逐点加强，不是独立证明。此前全卷积的定理也不能直接替换为中央窗定理。单列时准确等式是 $R-T_1=A$，并没有再减一次半素数。

设 $c=\log2$、 $D=B-cP$。在同一窗口内定义 $E=\sum_n D(n)R_a(N-n)$，则

$$
E=(1+c)T_1-cR=H+(1-c)J-cG.
$$

这给出一个检查归一化的有号量。S 的全带断言要求 $E=o(R)$；它并不等于旧路线的 $2cJ-H>0$。把所有含 $G$ 的量移到右侧，不会凭空得到解析节省。

## 6　一个不依赖猜想的平均基准（纸面证明）

先证任意固定带 $[b,d]$ 的一维累积量 $\sum_{m\le x}B_{b,d}(m)\sim L(b,d)x/\log x$。为避免把 $m$ 与 $x$ 的阈值混淆，先在 $(\alpha x,x]$ 上固定 $0<\alpha<1$。将 $m^b,m^d$ 替换为 $x^b,x^d$ 时，差异仅在 $q$ 属于 $[(\alpha x)^j,x^j]$（ $j=b,d$）的两端。素数定理给每带 $O_\alpha(x^j/\log x)$ 个 $q$，每个至多 $O_\alpha(x^{1-j}/\log x)$ 个素数搭档。若 $d=1/2$， $q\ge r$ 的误计也在上端带内；若 $d<1/2$，则最终自动 $q<r$。

替换后，对 $x^b<q\le x^d$ 的素数求和。因 $x/q\ge\sqrt x$，素数定理一致给出搭档数 $(1-\alpha+o(1))x/[q\log(x/q)]$。再对素数倒数作分部求和，即得 $(1-\alpha)L(b,d)x/\log x$ 的渐近。取 $\alpha=1/2$ 后分二进块求和：固定前若干块逐块取极限，至 $\sqrt x$ 以上的剩余块由同一块界的几何尾控制，以下至多 $\sqrt x$ 项。这就得到累积式。

**平均定理。** 令 $R_N,T_{1,N}$ 沿 W 的哥德巴赫中央窗取值，则无条件有

$$
\frac{\sum_{N\le X,\ 2\mid N}T_{1,N}(b,d)}{\sum_{N\le X,\ 2\mid N}R_N}\longrightarrow\frac{L(b,d)}{1+c_a}.
$$

证明：令 $x=n/X,y=(N-n)/X$，区域为 $x,y>0, x+y\le1, y\le3x, x\le3y$。对每个固定矩形，两列计数相乘，用一维累积式可知，除以 $X^2/\log^2 X$ 后趋于面积乘两列的密度常数。用有限网格从内外夹住该多边形，边界面积为零。偶数约束只去掉至少一格为偶数的部分；每列偶幸存值只有有限种，因为 $p^-=2$ 时必须 $m^a<2$，故损失 $O(X)$。分子常数为 $L(b,d)(1+c_a)$，分母为 $(1+c_a)^2$，公共正面积消去。证毕。

这个比值是**总量之比**，不是逐点比值的平均，更不是每个 $N$ 的定理。它比从独立性直接猜出答案多了一条可审计的基准，但完全容许孤立异常。

## 7　先攻不含全素数计数的形状检验

令 $L_-=\log(4/3), L_+=\log(3/2)$， $B_-,B_+$ 为相应低高带， $K=L_+B_- - L_-B_+$。对固定偶数的第一项试验可取

$$
Z_N=\sum_{n\in I_N} K(n)R_{1/3}(N-n),\qquad Z_N=o(T_{1,N})\quad(T_{1,N}>0).
$$

更准确的待证量词是：对每个 $\varepsilon>0$，充分大偶数均有 $|Z_N|\le\varepsilon T_{1,N}$，零分母时按原不等式理解。这是 S 的推论。它不用 $G$ 作归一化，也没有在和式里计入双素数行。上一节只证明了求和后带符号的抵消，不是绝对值和。

**反例闸门。** 在抽象表中把所有行都设成双半素数，低高带按 $L_-:L_+$ 混合并取整。则两列形状误差均可趋零，而没有一行双素数。故形状检验通过后，仍要找决定总质量的算术输入。若沿某一无穷偶数子列、 $T_{1,N}>0$ 且 $|Z_N|/T_{1,N}$ 有正下界，则 S 被推翻。孤立的小反例不能否定渐近命题。

第二项试验建议分开统计 $K\ast P$ 与 $K\ast B$，并在完全相同的窗口重跑定向删除：固定 $B$，删除 $B(N-p)=1$ 的素数行，前一项归零，后一项不动。若候选论证对这种改变完全不敏感，就必须说明它凭什么恢复相对素数的归一化。不把抽象表或删改过的素数指示当作反驳真实素数的例子。

## 8　有限复核

脚本 `terminal_band_probe.py` 用最小素因子筛，比较 $q^3>m$ 和 $q^5<m^2$，不以浮点对数分类。表中 $L,U$ 为全行幸存后所有列的低、高带格数，分母同为 $kR$。 $A$ 为全素数行数。四个示例是预设参数，不是最坏值搜索。

| 模式与参数 | 行数 | R | L | U | A | 低带占比 | 高带占比 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 哥德巴赫 $N=10^6$ | 500001 | 14026 | 4604 | 6536 | 5158 | 0.1641 | 0.2330 |
| 孪生 $M=500000$ | 500000 | 9961 | 3261 | 4665 | 3604 | 0.1637 | 0.2342 |
| $n^2+1$， $M=700$ | 700 | 111 | 17 | 30 | 64 | 0.1532 | 0.2703 |
| 相邻平方 $s=700$ | 1400 | 183 | 29 | 46 | 108 | 0.1585 | 0.2514 |

首次测试误把双列扣减恒等式用于单列，单列断言失败。分开修正后四族共十三个样本通过；另对 $2\le m\le30000$ 以独立试除核对分类。表中二次窗口样本很小，列合计也会掩盖列间偏差。有限数据不证明收敛。

## 9　与既有路线的边界与说明

- **对更强一致性纲领的边界。** 对一般不可约多项式不能逐素数写 $\rho(p)=k+O(p^{-1/2})$；例如 $t^2+1$ 在奇素数处根数为零或二，并不趋于一。更强的渐近等价若只给任意固定小于一的下界常数，也不能直接取一。从全窗换到较小整数窗时应先限制积分与计数窗口，或显式扣除端点。
- **二次剩余局部根计数。** 二次剩余倒数质量讨论的是局部根的供给；这里的 $q$ 必须在具体行上与素数搭档同时出现。即使有相应的局部供给定理，也尚无从供给到分带 S 的桥；任何 GRH 条件接口仍保留其假设。
- **张量与信息结构。** 单点秩和支撑集的恒等改写不产生节省。信息恢复在这里的明确作用是区分「因子位置的形状」与「整行的质量」，并记录截断后尚未受控的误差。两者都不列作证明前提。
- **关于零缺陷计数的补充条件。** 若缺陷数 $D$ 是按均匀行取样的非负整数，则均值 $\lambda$ 不能单独确定零点概率：恒为一和各半取零、二均值相同。若另证 $\Pr(D=0)=\exp(-\lambda+o(\lambda))$ 且 $\lambda=(k+o(1))\log\log M$，才能得到相应的对数指数；还须零缺陷恰对应全素数，并有移动族一致性。

### References and companion files

- The paper is self-contained. Earlier comparison-density and obstruction reports are archived in the author's public repository: <https://github.com/murongyunye/prime-pattern-results>.
- The conjecture is independent of, and does not rely for its proof on, any unproved auxiliary programme.
- The finite verification script is [terminal_band_probe.py](terminal_band_probe.py); it uses only the Python standard library.

**结语。** 对整行计数之前，先问合数那一边是否有可预测的内部结构。总量能告诉我们墙在哪里，分带能告诉我们该去哪里测量。两者之间仍缺一个逐点的算术估计。
