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

根据这一定理，设非零向量 $\boldsymbol{a}$ 位于直线 $l$ 上，那么对于直线 $l$ 上的任意一个向量 $\boldsymbol{b}$，都存在唯一一个实数 $\lambda$，使 $\boldsymbol{b}=\lambda\boldsymbol{a}$．也就是说，位于同一直线上的向量可以由位于这条直线上的一个非零向量表示，该向量被称为这条直线的**方向向量**．

---

向量的加、减、数乘运算统称为向量的线性运算．向量线性运算的结果仍是向量．

对于任意向量 $\boldsymbol{a}$，$\boldsymbol{b}$，以及任意实数 $\lambda$，$\mu_1$，$\mu_2$，恒有

$$
\lambda(\mu_1\boldsymbol{a}\pm\mu_2\boldsymbol{b})=\lambda\mu_1\boldsymbol{a}\pm\lambda\mu_2\boldsymbol{b}.
$$

---

## 数量积

### 向量的夹角

已知两个非零向量 $\boldsymbol{a}$，$\boldsymbol{b}$，$O$ 是平面上的任意一点，作 $\overrightarrow{OA}=\boldsymbol{a}$，$\overrightarrow{OB}=\boldsymbol{b}$，则 $\angle AOB=\theta$（$0\leqslant\theta\leqslant\pi$）叫做向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的夹角，记作 $\langle\boldsymbol{a},\boldsymbol{b}\rangle$．

显然，当 $\theta=0$ 时，$\boldsymbol{a}$ 与 $\boldsymbol{b}$ 同向；当 $\theta=\pi$ 时，$\boldsymbol{a}$ 与 $\boldsymbol{b}$ 反向．

如果 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的夹角是 $\frac{\pi}{2}$，我们说 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 垂直，记作 $\boldsymbol{a}\perp\boldsymbol{b}$．

下图中，$\angle AOB=\theta$ 即向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的夹角：

```asy align="center"
size(9cm);
usepackage("amsmath");
pair O = (0, 0), A = (2, 0), B = (1.3, 1.15);
draw(O--A, blue+1bp, Arrow(2mm));
draw(O--B, red+1bp, Arrow(2mm));
draw(arc(O, 0.55, 0, 42), darkgreen);
dot(O); dot(A); dot(B);
label("$O$", O, SW);
label("$A$", A, SE);
label("$B$", B, N);
label("$\boldsymbol{a}$", (O + A)/2, S);
label("$\boldsymbol{b}$", (O + B)/2, NW);
label("$\theta$", (0.6, 0.2), darkgreen);
```

### 数量积的定义

已知两个非零向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$，它们的夹角为 $\theta$，我们把数量 $\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert\cos\theta$ 叫做向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的**数量积**（或内积、点乘），记作 $\boldsymbol{a}\cdot\boldsymbol{b}$，即

$$
\boldsymbol{a}\cdot\boldsymbol{b}
=\left\lvert\boldsymbol{a}\right\rvert
\left\lvert\boldsymbol{b}\right\rvert\cos\theta.
$$

特别地，规定零向量与任一向量的数量积为 $0$．

对比向量的线性运算，我们发现，向量线性运算的结果是一个向量，而两个向量的数量积是一个数量，这个数量的大小与两个向量的长度及其夹角有关．

### 投影向量

设 $\boldsymbol{a}$，$\boldsymbol{b}$ 是两个非零向量，$\overrightarrow{AB}=\boldsymbol{a}$，$\overrightarrow{CD}=\boldsymbol{b}$．过 $\overrightarrow{AB}$ 的起点 $A$ 和终点 $B$，分别作 $\overrightarrow{CD}$ 所在直线的垂线，垂足分别为 $A_1$，$B_1$，得到 $\overrightarrow{A_1B_1}$．我们称上述变换为向量 $\boldsymbol{a}$ 向向量 $\boldsymbol{b}$ 投影，$\overrightarrow{A_1B_1}$ 叫做向量 $\boldsymbol{a}$ 在向量 $\boldsymbol{b}$ 上的**投影向量**．

下图中，虚线为过 $A$，$B$ 分别向 $\overrightarrow{CD}$ 所在直线所作的垂线，绿色箭头即投影向量 $\overrightarrow{A_1B_1}$：

```asy align="center"
size(10cm);
usepackage("amsmath");
pair C = (-0.2, 0), D = (3.0, 0), A = (0.6, 1.4), B = (1.8, 2.0);
pair A1 = (0.6, 0), B1 = (1.8, 0);
draw(C--D, red+1bp, Arrow(2mm));
draw(A--B, blue+1bp, Arrow(2mm));
draw(A--A1, dashed+gray);
draw(B--B1, dashed+gray);
draw(A1--B1, darkgreen+2bp, Arrow(2mm));
dot(C); dot(D); dot(A); dot(B); dot(A1); dot(B1);
label("$C$", C, SW); label("$D$", D, SE);
label("$A$", A, NW); label("$B$", B, N);
label("$A_1$", A1, SW); label("$B_1$", B1, SE);
label("$\boldsymbol{a}$", (A + B)/2 + (0.18, 0.1), NW);
label("$\boldsymbol{b}$", (2.5, 0.28), N);
label("$\overrightarrow{A_1B_1}$", (1.2, -0.55), S);
```

### 数量积的性质

由向量数量积的定义，可以得到向量数量积的如下重要性质．

设 $\boldsymbol{a}$，$\boldsymbol{b}$ 是非零向量，它们的夹角是 $\theta$，$\boldsymbol{e}$ 是与 $\boldsymbol{b}$ 方向相同的单位向量，则

（1）$\boldsymbol{a}\cdot\boldsymbol{e}=\boldsymbol{e}\cdot\boldsymbol{a}=\left\lvert\boldsymbol{a}\right\rvert\cos\theta$；

（2）$\boldsymbol{a}\perp\boldsymbol{b}\Longleftrightarrow\boldsymbol{a}\cdot\boldsymbol{b}=0$；

（3）当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 同向时，$\boldsymbol{a}\cdot\boldsymbol{b}=\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert$；当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 反向时，$\boldsymbol{a}\cdot\boldsymbol{b}=-\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert$．特别地，$\boldsymbol{a}\cdot\boldsymbol{a}=\left\lvert\boldsymbol{a}\right\rvert^2$ 或 $\left\lvert\boldsymbol{a}\right\rvert=\sqrt{\boldsymbol{a}\cdot\boldsymbol{a}}$．

此外，由 $\left\lvert\cos\theta\right\rvert\leqslant 1$ 还可以得到

（4）$\left\lvert\boldsymbol{a}\cdot\boldsymbol{b}\right\rvert\leqslant\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert$．

!!! question "思考"

    如果 $\boldsymbol{a}\cdot\boldsymbol{b}=0$，是否有 $\boldsymbol{a}=\boldsymbol{0}$，或 $\boldsymbol{b}=\boldsymbol{0}$？

    ??? info "答案"

        不一定，可能是垂直向量．

!!! note "记号"

    $\boldsymbol{a}\cdot\boldsymbol{a}$ 常常记作 $\boldsymbol{a}^2$．

### 数量积的运算律

由向量数量积的定义，可以发现下列运算律成立：

对于向量 $\boldsymbol{a}$，$\boldsymbol{b}$，$\boldsymbol{c}$ 和实数 $\lambda$，有

1. $\boldsymbol{a}\cdot\boldsymbol{b}=\boldsymbol{b}\cdot\boldsymbol{a}$；
2. $\left(\lambda\boldsymbol{a}\right)\cdot\boldsymbol{b}=\lambda\left(\boldsymbol{a}\cdot\boldsymbol{b}\right)=\boldsymbol{a}\cdot\left(\lambda\boldsymbol{b}\right)$；
3. $\left(\boldsymbol{a}+\boldsymbol{b}\right)\cdot\boldsymbol{c}=\boldsymbol{a}\cdot\boldsymbol{c}+\boldsymbol{b}\cdot\boldsymbol{c}$．


!!! question "思考"

    向量的数量积是否满足结合律 $\boldsymbol{a}\cdot(\boldsymbol{b}\cdot\boldsymbol{c})=(\boldsymbol{a}\cdot\boldsymbol{b})\cdot\boldsymbol{c}$？

    ??? info "答案"
        不满足结合律．

        容易举出一个反例：只需取 $\boldsymbol{a}$ 与 $\boldsymbol{c}$ 具有不同方向．

---

## 平面向量基本定理

!!! note "平面向量基本定理"

    如果 $\boldsymbol{e}_1$，$\boldsymbol{e}_2$ 是同一平面内的两个不共线向量，那么对于这一平面内的任一向量 $\boldsymbol{a}$，有且只有一对实数 $\lambda_1$，$\lambda_2$，使

    $$
    \boldsymbol{a}=\lambda_1\boldsymbol{e}_1+\lambda_2\boldsymbol{e}_2.
    $$

若 $\boldsymbol{e}_1$，$\boldsymbol{e}_2$ 不共线，我们把 $\left\{\boldsymbol{e}_1,\boldsymbol{e}_2\right\}$ 叫做表示这一平面内所有向量的一个**基底**．

下图中，向量 $\boldsymbol{a}$ 可以表示为 $\boldsymbol{e}_1$ 与 $\boldsymbol{e}_2$ 的线性组合 $\boldsymbol{a}=\lambda_1\boldsymbol{e}_1+\lambda_2\boldsymbol{e}_2$：

```asy align="center"
size(10cm);
usepackage("amsmath");
pair O = (0, 0), E1 = (2, 0), E2 = (0.8, 1.3);
pair P = (1.8, 0), Q = (0.56, 0.91), A = P + Q;
draw(O--E1, blue+1bp, Arrow(2mm));
draw(O--E2, red+1bp, Arrow(2mm));
draw(P--A, dashed+gray);
draw(Q--A, dashed+gray);
draw(O--A, darkgreen+1bp, Arrow(2mm));
dot(O); dot(E1); dot(E2); dot(A);
label("$O$", O, SW);
label("$\boldsymbol{e}_1$", E1, SE);
label("$\boldsymbol{e}_2$", E2, NW);
label("$\boldsymbol{a}$", (O + A)/2, NW);
```

由平面向量基本定理可知，任一向量都可以由同一个基底唯一表示，这为我们研究问题带来了极大的方便．
