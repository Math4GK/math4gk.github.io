# 平面向量

## 向量的概念

既有大小又有方向的量称为**向量**，也称为**矢量**；只有大小、没有方向的量称为**数量**．

在线段 $AB$ 的两个端点中规定一个顺序，以 $A$ 为起点、$B$ 为终点，就说线段 $AB$ 具有方向，这样的线段称为**有向线段**，记作 $\overrightarrow{AB}$，并在终点处画上箭头表示它的方向．有向线段包含**起点、方向、长度**三个要素，知道了起点、方向和长度，它的终点就唯一确定；线段 $AB$ 的长度也叫做有向线段 $\overrightarrow{AB}$ 的长度，记作 $\left\lvert\overrightarrow{AB}\right\rvert$．

向量可以用有向线段表示：有向线段的长度表示向量的大小，有向线段的方向表示向量的方向．向量 $\overrightarrow{AB}$ 的大小称为向量 $\overrightarrow{AB}$ 的**长度**（或称**模**），记作 $\left\lvert\overrightarrow{AB}\right\rvert$．向量也可以用字母 $\boldsymbol{a},\boldsymbol{b},\boldsymbol{c},\cdots$ 表示．

向量可以平移而不改变其大小和方向，因此通常把大小和方向都相同的有向线段看作同一个向量．长度相等且方向相同的向量称为**相等向量**，向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 相等记作 $\boldsymbol{a}=\boldsymbol{b}$．任意两个相等的非零向量都可用同一条有向线段表示，并且与有向线段的起点无关；两条方向相同且长度相等的有向线段表示同一个向量，因为向量完全由它的模和方向确定．例如，若 $\overrightarrow{AB}$ 与 $\overrightarrow{CD}$ 的大小和方向都相同，则

$$
\overrightarrow{AB}=\overrightarrow{CD}.
$$

下图中两支蓝色箭头的起点不同，但长度和方向相同，因此表示同一个向量：

```asy align="center"
size(8cm);
usepackage("amsmath");
pair A = (0, 0), B = (1.5, 0.65), C = (2.4, 0.1), D = C + (B - A);
draw(A--B, blue+1bp, Arrow(2mm));
draw(C--D, blue+1bp, Arrow(2mm));
dot(A); dot(B); dot(C); dot(D);
label("$A$", A, SW); label("$B$", B, SE);
label("$C$", C, SW); label("$D$", D, SE);
```

模为 $0$ 的向量称为**零向量**，记为 $\boldsymbol{0}$；长度等于 $1$ 个单位长度的向量称为**单位向量**．零向量的方向不确定．

方向相同或相反的非零向量称为**平行向量**，向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 平行记作 $\boldsymbol{a}\parallel\boldsymbol{b}$[^1]．我们规定：零向量与任意向量平行，即对于任意向量 $\boldsymbol{a}$，都有 $\boldsymbol{0}\parallel\boldsymbol{a}$．

[^1]: 这里的平行符号按照中国习惯为斜杠 $\operatorname{/\!/}$，国际标准为竖杠 $\mathbin{\|}$．

任取一条与 $\boldsymbol{a}$ 所在直线平行的直线 $l$，在 $l$ 上任取一点 $O$，可分别作出 $\overrightarrow{OA}=\boldsymbol{a}$，$\overrightarrow{OB}=\boldsymbol{b}$，$\overrightarrow{OC}=\boldsymbol{c}$，即任一组平行向量都可以平移到同一条直线上，因此平行向量也叫做**共线向量**．

对于平面中的点 $O,A$，向量 $\overrightarrow{OA}$ 称为点 $A$ 相对于原点 $O$ 的**位置向量**．固定原点后，平面中的每个点都对应唯一的位置向量，反之亦然．

---

## 向量的加法与减法

向量加法可以用**三角形法则**或**平行四边形法则**定义．对于任意平面向量 $\boldsymbol{a},\boldsymbol{b}$，将 $\boldsymbol{b}$ 平移到 $\boldsymbol{a}$ 的终点处，则从 $\boldsymbol{a}$ 的起点指向平移后 $\boldsymbol{b}$ 的终点的向量就是 $\boldsymbol{a}+\boldsymbol{b}$．

三角形法则将两个向量首尾相接，和向量从第一个向量的起点指向第二个向量的终点：

```asy align="center"
size(12cm);
usepackage("amsmath");
pair O = (0, 0), A = (2, 0), B = (2.8, 1.3);
draw(O--A, blue+1bp, Arrow(2mm));
draw(A--B, red+1bp, Arrow(2mm));
draw(O--B, darkgreen+1bp, Arrow(2mm));
dot(O); dot(A); dot(B);
label("$\boldsymbol{a}$", (A + O)/2, S);
label("$\boldsymbol{b}$", (A + B)/2, SE);
label("$\boldsymbol{a}+\boldsymbol{b}$", (B + O)/2, NW);
```

平行四边形法则则将两个向量平移到共同起点，平行四边形的对角线表示它们的和：

```asy align="center"
size(12cm);
usepackage("amsmath");
pair O = (0, 0), A = (2, 0), B = (0.7, 1.3), C = A + B;
draw(O--A, blue+1bp, Arrow(2mm));
draw(O--B, red+1bp, Arrow(2mm));
draw(A--C, dashed+gray);
draw(B--C, dashed+gray);
draw(O--C, darkgreen+1bp, Arrow(2mm));
dot(O); dot(A); dot(B); dot(C);
label("$\boldsymbol{a}$", (A + O)/2, S);
label("$\boldsymbol{b}$", (B + O)/2, NW);
label("$\boldsymbol{a}+\boldsymbol{b}$", (B + A)/2, SE);
```

向量加法满足交换律和结合律：

$$
\boldsymbol{a}+\boldsymbol{b}=\boldsymbol{b}+\boldsymbol{a},\qquad
\left(\boldsymbol{a}+\boldsymbol{b}\right)+\boldsymbol{c}
=\boldsymbol{a}+\left(\boldsymbol{b}+\boldsymbol{c}\right).
$$

---

与向量 $\boldsymbol{a}$ 长度相等、方向相反的向量称为 $\boldsymbol{a}$ 的**相反向量**，记作 $-\boldsymbol{a}$．例如，$\overrightarrow{BA}=-\overrightarrow{AB}$．零向量的相反向量仍是零向量，即 $-\boldsymbol{0}=\boldsymbol{0}$．

向量减法定义为加上被减向量的相反向量：

$$
\boldsymbol{a}-\boldsymbol{b}=\boldsymbol{a}+\left(-\boldsymbol{b}\right).
$$

在实际计算中，也常使用**三角形法则**描述．两个向量的起点相同时，差向量从被减向量的终点指向减向量的终点：

```asy align="center"
size(12cm);
usepackage("amsmath");
pair O = (0, 0), A = (2, 0), B = (2.8, 1.3);
draw(O--A, blue+1bp, Arrow(2mm));
draw(O--B, red+1bp, Arrow(2mm));
draw(B--A, darkgreen+1bp, Arrow(2mm));
dot(O); dot(A); dot(B);
label("$\boldsymbol{a}$", (A + O)/2, S);
label("$\boldsymbol{b}$", (B + O)/2, NW);
label("$\boldsymbol{a}-\boldsymbol{b}$", (B + A)/2, SE);
```

---

向量的加减常用于将复杂的向量表示拆分为若干条线段向量，或将首尾相接的向量合并：

若 $A,B,C$ 是平面中的点，则

$$
\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC},
\qquad
\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}.
$$

---

## 数乘与共线向量

一般地，实数 $\lambda$ 与向量 $\boldsymbol{a}$ 的积是一个向量，这种运算叫做**向量的数乘**，记作 $\lambda\boldsymbol{a}$，它的长度与方向规定如下：

1. $\left\lvert\lambda\boldsymbol{a}\right\rvert=\left\lvert\lambda\right\rvert\left\lvert\boldsymbol{a}\right\rvert$；
2. 当 $\lambda>0$ 时，$\lambda\boldsymbol{a}$ 的方向与 $\boldsymbol{a}$ 的方向相同；当 $\lambda<0$ 时，$\lambda\boldsymbol{a}$ 的方向与 $\boldsymbol{a}$ 的方向相反．

由 1 可知，当 $\lambda=0$ 时，$\lambda\boldsymbol{a}=\boldsymbol{0}$；

由 1、2 可知，$(-1)\boldsymbol{a}=-\boldsymbol{a}$．

数乘满足分配律和结合律：

$$
\lambda\left(\boldsymbol{a}+\boldsymbol{b}\right)
=\lambda\boldsymbol{a}+\lambda\boldsymbol{b},\qquad
\left(\lambda+\mu\right)\boldsymbol{a}
=\lambda\boldsymbol{a}+\mu\boldsymbol{a},\qquad
\lambda\left(\mu\boldsymbol{a}\right)
=\left(\lambda\mu\right)\boldsymbol{a}.
$$

可以发现，实数与向量的积与原向量共线．事实上，对于向量 $\boldsymbol{a}$（$\boldsymbol{a}\ne\boldsymbol{0}$）与 $\boldsymbol{b}$，如果有一个实数 $\lambda$ 使 $\boldsymbol{b}=\lambda\boldsymbol{a}$，那么由向量数乘的定义可知 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 共线．

反过来，已知向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 共线，且向量 $\boldsymbol{b}$ 的长度是向量 $\boldsymbol{a}$ 的长度的 $\mu$ 倍，即 $\left\lvert\boldsymbol{b}\right\rvert=\mu\left\lvert\boldsymbol{a}\right\rvert$，那么当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 同方向时，有 $\boldsymbol{b}=\mu\boldsymbol{a}$；当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 反方向时，有 $\boldsymbol{b}=-\mu\boldsymbol{a}$．

综上，我们有如下定理：

!!! note "共线向量定理"

    向量 $\boldsymbol{a}$（$\boldsymbol{a}\ne\boldsymbol{0}$）与 $\boldsymbol{b}$ 共线的充要条件是：存在唯一一个实数 $\lambda$，使 $\boldsymbol{b}=\lambda\boldsymbol{a}$．

    用式子[^2]表示，即

    $$
    \boldsymbol{a}\ne\boldsymbol{0}:\quad
    \boldsymbol{b}\parallel\boldsymbol{a}
    \Longleftrightarrow \exists! \lambda\in\mathbb{R},\;
    \boldsymbol{b}=\lambda\boldsymbol{a}.
    $$

[^2]: 式中 $\exists!$ 表示“存在唯一一个”，形式化地，可以被拆分为两个量词：$\exists! x\,P(x)\;\equiv\;\exists x\bigl(P(x)\land \forall y(P(y)\rightarrow y=x)\bigr)$．

根据这一定理，设非零向量 $\boldsymbol{a}$ 位于直线 $l$ 上，那么对于直线 $l$ 上的任意一个向量 $\boldsymbol{b}$，都存在唯一一个实数 $\lambda$，使 $\boldsymbol{b}=\lambda\boldsymbol{a}$．也就是说，位于同一直线上的向量可以由位于这条直线上的一个非零向量表示．

---

向量的加、减、数乘运算统称为向量的线性运算．向量线性运算的结果仍是向量．

对于任意向量 $\boldsymbol{a}$，$\boldsymbol{b}$，以及任意实数 $\lambda$，$\mu_1$，$\mu_2$，恒有

$$
\lambda(\mu_1\boldsymbol{a}\pm\mu_2\boldsymbol{b})=\lambda\mu_1\boldsymbol{a}\pm\lambda\mu_2\boldsymbol{b}.
$$
