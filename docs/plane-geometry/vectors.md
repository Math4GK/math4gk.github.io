# 平面向量基础

## 向量的概念

既有大小又有方向的量称为**向量**，也称为**矢量**；只有大小、没有方向的量称为**数量**．

已知起点 $A$ 和终点 $B$ 的向量可以表示为 $\overrightarrow{AB}$．

向量也可以用粗体字母 $\boldsymbol{a},\boldsymbol{b},\boldsymbol{c},\cdots$ 表示，其长度记作 $\left\lvert\boldsymbol{a}\right\rvert$；手写时，向量 $\boldsymbol{a}$ 也常写成 $\overrightarrow{a}$．

!!! note "有向线段的定义"

    在线段 $AB$ 的两个端点中规定一个顺序，以 $A$ 为起点、$B$ 为终点，就说线段 $AB$ 具有方向，这样的线段称为**有向线段**，记作 $\overrightarrow{AB}$，并在终点处画上箭头表示它的方向．

    有向线段包含**起点、方向、长度**三个要素，知道了起点、方向和长度，它的终点就唯一确定；线段 $AB$ 的长度也叫做有向线段 $\overrightarrow{AB}$ 的长度，记作 $\left\lvert\overrightarrow{AB}\right\rvert$．

!!! note "向量的长度"

    向量可以用有向线段表示：有向线段的长度表示向量的大小，有向线段的方向表示向量的方向．向量 $\overrightarrow{AB}$ 的大小称为向量 $\overrightarrow{AB}$ 的**长度**（或称**模**），记作 $\left\lvert\overrightarrow{AB}\right\rvert$．

!!! note "相等向量的定义"

    向量可以平移而不改变其大小和方向，因此通常把大小和方向都相同的有向线段看作同一个向量．长度相等且方向相同的向量称为**相等向量**，向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 相等记作 $\boldsymbol{a}=\boldsymbol{b}$．任意两个相等的非零向量都可用同一条有向线段表示，并且与有向线段的起点无关；两条方向相同且长度相等的有向线段表示同一个向量，因为向量完全由它的模和方向确定．例如，若 $\overrightarrow{AB}$ 与 $\overrightarrow{CD}$ 的大小和方向都相同，则

    $$
    \overrightarrow{AB}=\overrightarrow{CD}.
    $$

下图中两支蓝色箭头的起点不同，但长度和方向相同，因此表示同一个向量：

``` asy align="center"
size(8cm);
usepackage("amsmath");
pair A = (0, 0), B = (1.5, 0.65), C = (2.4, 0.1), D = C + (B - A);
draw(A--B, blue+1bp, Arrow(2mm));
draw(C--D, blue+1bp, Arrow(2mm));
dot(A); dot(B); dot(C); dot(D);
label("$A$", A, SW); label("$B$", B, SE);
label("$C$", C, SW); label("$D$", D, SE);
```

!!! note "零向量与单位向量"

    模为 $0$ 的向量称为**零向量**，记为 $\boldsymbol{0}$，其方向任意；长度等于 $1$ 个单位长度的向量称为**单位向量**．

!!! note "平行向量的定义"

    方向相同或相反的非零向量称为**平行向量**，向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 平行记作 $\boldsymbol{a}\parallel\boldsymbol{b}$[^1]．我们规定：零向量与任意向量平行，即对于任意向量 $\boldsymbol{a}$，都有 $\boldsymbol{0}\parallel\boldsymbol{a}$．

!!! note "共线向量"

    设 $\boldsymbol{a},\boldsymbol{b},\boldsymbol{c}$ 是三个非零的平行向量．任取一条与 $\boldsymbol{a}$ 所在直线平行的直线 $l$，在 $l$ 上任取一点 $O$，可分别在 $l$ 上作出 $\overrightarrow{OA}=\boldsymbol{a}$，$\overrightarrow{OB}=\boldsymbol{b}$，$\overrightarrow{OC}=\boldsymbol{c}$．这就是说，任一组平行向量都可以平移到同一条直线上，因此平行向量也叫做**共线向量**．

!!! note "位置向量的定义"

    在平面内取定一点 $O$ 作为原点，对于平面内的点 $A$，向量 $\overrightarrow{OA}$ 称为点 $A$ 相对于原点 $O$ 的**位置向量**．原点固定后，平面中的每个点都对应唯一的位置向量，反之亦然．

---

## 向量的加法与减法

!!! note "向量加法的定义"

    向量加法可以用**三角形法则**或**平行四边形法则**定义．对于任意平面向量 $\boldsymbol{a},\boldsymbol{b}$，将 $\boldsymbol{b}$ 平移到 $\boldsymbol{a}$ 的终点处，则从 $\boldsymbol{a}$ 的起点指向平移后 $\boldsymbol{b}$ 的终点的向量就是 $\boldsymbol{a}+\boldsymbol{b}$（三角形法则）；也可以把 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 平移到同一起点，以它们为邻边作平行四边形，则从公共起点出发的对角线向量就是 $\boldsymbol{a}+\boldsymbol{b}$（平行四边形法则）．

三角形法则将两个向量首尾相接，和向量从第一个向量的起点指向第二个向量的终点：

``` asy align="center"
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

``` asy align="center"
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

!!! note "向量加法的运算律"

    向量加法满足交换律和结合律：

    $$
    \boldsymbol{a}+\boldsymbol{b}=\boldsymbol{b}+\boldsymbol{a},\qquad
    \left(\boldsymbol{a}+\boldsymbol{b}\right)+\boldsymbol{c}
    =\boldsymbol{a}+\left(\boldsymbol{b}+\boldsymbol{c}\right).
    $$

!!! note "相反向量的定义"

    与向量 $\boldsymbol{a}$ 长度相等、方向相反的向量称为 $\boldsymbol{a}$ 的**相反向量**，记作 $-\boldsymbol{a}$．例如，$\overrightarrow{BA}=-\overrightarrow{AB}$．零向量的相反向量仍是零向量，即 $-\boldsymbol{0}=\boldsymbol{0}$．

    显然，$\boldsymbol{a}+\left(-\boldsymbol{a}\right)=\boldsymbol{0}$．

!!! note "向量减法的定义"

    向量 $\boldsymbol{a}$ 减去向量 $\boldsymbol{b}$，等于加上 $\boldsymbol{b}$ 的相反向量：

    $$
    \boldsymbol{a}-\boldsymbol{b}=\boldsymbol{a}+\left(-\boldsymbol{b}\right).
    $$

    在 $\boldsymbol{a}-\boldsymbol{b}$ 中，$\boldsymbol{a}$ 称为被减向量，$\boldsymbol{b}$ 称为减向量．

在实际计算中，也常使用**三角形法则**描述．两个向量的起点相同时，差向量从减向量的终点指向被减向量的终点：

``` asy align="center"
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

向量的加减常用于将复杂的向量表示拆分为若干条线段向量，或将首尾相接的向量合并：

!!! note "有向线段的基本关系"

    若 $A,B,C$ 是平面中的点，$O$ 为平面内任意一点，则

    $$
    \overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC},
    \qquad
    \overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}.
    $$

---

## 数乘与共线向量

!!! note "向量数乘的定义"

    一般地，实数 $\lambda$ 与向量 $\boldsymbol{a}$ 的积是一个向量，这种运算叫做**向量的数乘**，记作 $\lambda\boldsymbol{a}$，它的长度与方向规定如下：

    1. $\left\lvert\lambda\boldsymbol{a}\right\rvert=\left\lvert\lambda\right\rvert\left\lvert\boldsymbol{a}\right\rvert$；
    2. 当 $\lambda>0$ 时，$\lambda\boldsymbol{a}$ 的方向与 $\boldsymbol{a}$ 的方向相同；当 $\lambda<0$ 时，$\lambda\boldsymbol{a}$ 的方向与 $\boldsymbol{a}$ 的方向相反．

    由 1 可知，当 $\lambda=0$ 时，$\lambda\boldsymbol{a}=\boldsymbol{0}$；

    由 1、2 可知，$(-1)\boldsymbol{a}=-\boldsymbol{a}$．

!!! note "向量数乘的运算律"

    数乘满足分配律和结合律：

    $$
    \lambda\left(\boldsymbol{a}+\boldsymbol{b}\right)
    =\lambda\boldsymbol{a}+\lambda\boldsymbol{b},\qquad
    \left(\lambda+\mu\right)\boldsymbol{a}
    =\lambda\boldsymbol{a}+\mu\boldsymbol{a},\qquad
    \lambda\left(\mu\boldsymbol{a}\right)
    =\left(\lambda\mu\right)\boldsymbol{a}.
    $$

可以发现，实数与向量的积 $\lambda\boldsymbol{a}$ 与原向量 $\boldsymbol{a}$ 共线．事实上，对于向量 $\boldsymbol{a}$（$\boldsymbol{a}\ne\boldsymbol{0}$）与 $\boldsymbol{b}$，如果有一个实数 $\lambda$ 使 $\boldsymbol{b}=\lambda\boldsymbol{a}$，那么由向量数乘的定义可知 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 共线．

反过来，已知非零向量 $\boldsymbol{a}$ 与向量 $\boldsymbol{b}$ 共线．若 $\boldsymbol{b}=\boldsymbol{0}$，取 $\lambda=0$ 即有 $\boldsymbol{b}=\lambda\boldsymbol{a}$；若 $\boldsymbol{b}\ne\boldsymbol{0}$，设 $\left\lvert\boldsymbol{b}\right\rvert=\mu\left\lvert\boldsymbol{a}\right\rvert$（$\mu>0$），则当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 同方向时，有 $\boldsymbol{b}=\mu\boldsymbol{a}$；当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 反方向时，有 $\boldsymbol{b}=-\mu\boldsymbol{a}$．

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

!!! note "方向向量的定义"

    设非零向量 $\boldsymbol{a}$ 与直线 $l$ 平行．由共线向量定理，对于与 $l$ 平行的任意向量 $\boldsymbol{b}$，都存在唯一一个实数 $\lambda$，使 $\boldsymbol{b}=\lambda\boldsymbol{a}$．也就是说，与同一直线平行的所有向量都可以由其中一个非零向量表示，这个非零向量称为该直线的**方向向量**．

!!! note "向量线性运算的定义"

    向量的加、减、数乘运算统称为**向量的线性运算**．向量线性运算的结果仍是向量．

!!! note "向量线性运算的性质"

    对于任意向量 $\boldsymbol{a}$，$\boldsymbol{b}$，以及任意实数 $\lambda$，$\mu_1$，$\mu_2$，恒有

    $$
    \lambda(\mu_1\boldsymbol{a}\pm\mu_2\boldsymbol{b})=\lambda\mu_1\boldsymbol{a}\pm\lambda\mu_2\boldsymbol{b}.
    $$

### 定比分点公式 { #section-formula }

共线向量定理也可以用点的位置关系表述：

!!! note "定比分点公式"

    设 $A$，$B$ 是平面内不同的两点，$P$ 在直线 $AB$ 上，根据共线向量定理，存在唯一的实数 $t$，使

    $$
    \overrightarrow{AP}=t\overrightarrow{AB}.
    $$

    对平面内任意一点 $O$，这也等价于

    $$
    \overrightarrow{OP}
    =\left(1-t\right)\overrightarrow{OA}
    +t\overrightarrow{OB}.
    $$

    特殊地，当 $P$ 是线段 $AB$ 的中点 $M$ 时，$t=\frac{1}{2}$，从而

    $$
    \overrightarrow{OM}
    =\frac{1}{2}\left(\overrightarrow{OA}+\overrightarrow{OB}\right);
    $$

    一般来说，当 $P$ 在直线 $AB$ 上且 $\overrightarrow{AP}=\lambda\overrightarrow{PB}$ 时，$t=\frac{\lambda}{1+\lambda}$，从而

    $$
    \overrightarrow{OP}
    =\frac{\lambda}{1+\lambda}\overrightarrow{OA}
    +\frac{1}{1+\lambda}\overrightarrow{OB},
    $$

    这个式子通常被称为**定比分点公式**．

根据定比分点公式，立即得到一个推论：

!!! note "三点共线的判定"

    设 $A$，$B$，$C$ 是平面内不同的三点，则 $A$，$B$，$C$ 共线的充要条件是存在不全为零的实数 $a,b,c$，使得 $a+b+c=0$ 且

    $$
    a\overrightarrow{OA}+b\overrightarrow{OB}+c\overrightarrow{OC}=\boldsymbol{0}.
    $$

---

## 数量积

### 向量的夹角

!!! note "向量夹角的定义"

    已知两个非零向量 $\boldsymbol{a}$，$\boldsymbol{b}$，$O$ 是平面上的任意一点，作 $\overrightarrow{OA}=\boldsymbol{a}$，$\overrightarrow{OB}=\boldsymbol{b}$，则 $\angle AOB=\theta$（$0\leqslant\theta\leqslant\pi$）叫做向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的**夹角**，记作 $\langle\boldsymbol{a},\boldsymbol{b}\rangle$．

    显然，当 $\theta=0$ 时，$\boldsymbol{a}$ 与 $\boldsymbol{b}$ 同向；当 $\theta=\pi$ 时，$\boldsymbol{a}$ 与 $\boldsymbol{b}$ 反向．

!!! note "向量垂直的定义"

    如果 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的夹角是 $\frac{\pi}{2}$，我们说 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ **垂直**，记作 $\boldsymbol{a}\perp\boldsymbol{b}$．

下图中，$\angle AOB=\theta$ 即向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的夹角：

``` asy align="center"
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

!!! note "数量积的定义"

    已知两个非零向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$，它们的夹角为 $\theta$，我们把数量 $\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert\cos\theta$ 叫做向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的**数量积**（或内积、点积），记作 $\boldsymbol{a}\cdot\boldsymbol{b}$，即

    $$
    \boldsymbol{a}\cdot\boldsymbol{b}
    =\left\lvert\boldsymbol{a}\right\rvert
    \left\lvert\boldsymbol{b}\right\rvert\cos\theta.
    $$

    特别地，规定零向量与任一向量的数量积为 $0$．

对比向量的线性运算，我们发现，向量线性运算的结果是一个向量，而两个向量的数量积是一个数量，这个数量的大小与两个向量的长度及其夹角有关．

### 投影向量

!!! note "投影向量的定义"

    设 $\boldsymbol{a}$，$\boldsymbol{b}$ 是两个非零向量，$\overrightarrow{AB}=\boldsymbol{a}$，$\overrightarrow{CD}=\boldsymbol{b}$．过 $\overrightarrow{AB}$ 的起点 $A$ 和终点 $B$，分别作 $\overrightarrow{CD}$ 所在直线的垂线，垂足分别为 $A_1$，$B_1$，得到 $\overrightarrow{A_1B_1}$．我们称上述变换为向量 $\boldsymbol{a}$ 向向量 $\boldsymbol{b}$ 投影，$\overrightarrow{A_1B_1}$ 叫做向量 $\boldsymbol{a}$ 在向量 $\boldsymbol{b}$ 上的**投影向量**．

下图中，虚线为过 $A$，$B$ 分别向 $\overrightarrow{CD}$ 所在直线所作的垂线，绿色箭头即投影向量 $\overrightarrow{A_1B_1}$：

``` asy align="center"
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

!!! note "投影向量的计算"

    设 $\boldsymbol{e}$ 是与 $\boldsymbol{b}$ 同方向的单位向量，向量 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的夹角为 $\theta$，则

    $$
    \overrightarrow{A_1B_1}
    =\left\lvert\boldsymbol{a}\right\rvert\cos\theta\,\boldsymbol{e}
    =\frac{\boldsymbol{a}\cdot\boldsymbol{b}}{\left\lvert\boldsymbol{b}\right\rvert}\boldsymbol{e}
    =\frac{\boldsymbol{a}\cdot\boldsymbol{b}}{\left\lvert\boldsymbol{b}\right\rvert^2}\boldsymbol{b}.
    $$

    当 $\theta$ 为锐角时，投影向量与 $\boldsymbol{b}$ 同向；当 $\theta$ 为钝角时，投影向量与 $\boldsymbol{b}$ 反向；当 $\theta=\frac{\pi}{2}$ 时，投影向量为 $\boldsymbol{0}$．

### 数量积的性质

!!! note "数量积的性质"

    设 $\boldsymbol{a}$，$\boldsymbol{b}$ 是非零向量，它们的夹角是 $\theta$，$\boldsymbol{e}$ 是与 $\boldsymbol{b}$ 方向相同的单位向量，则

    1. $\boldsymbol{a}\cdot\boldsymbol{e}=\boldsymbol{e}\cdot\boldsymbol{a}=\left\lvert\boldsymbol{a}\right\rvert\cos\theta$；

    2. $\boldsymbol{a}\perp\boldsymbol{b}\Longleftrightarrow\boldsymbol{a}\cdot\boldsymbol{b}=0$；

    3. 当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 同向时，$\boldsymbol{a}\cdot\boldsymbol{b}=\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert$；当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 反向时，$\boldsymbol{a}\cdot\boldsymbol{b}=-\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert$．特别地，$\boldsymbol{a}\cdot\boldsymbol{a}=\left\lvert\boldsymbol{a}\right\rvert^2$ 或 $\left\lvert\boldsymbol{a}\right\rvert=\sqrt{\boldsymbol{a}\cdot\boldsymbol{a}}$；

    4. 由 $\left\lvert\cos\theta\right\rvert\leqslant 1$ 可得 $\left\lvert\boldsymbol{a}\cdot\boldsymbol{b}\right\rvert\leqslant\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert$，当且仅当 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 共线时取等号．

!!! question "思考"

    如果 $\boldsymbol{a}\cdot\boldsymbol{b}=0$，是否有 $\boldsymbol{a}=\boldsymbol{0}$，或 $\boldsymbol{b}=\boldsymbol{0}$？

    ??? info "答案"

        不一定．$\boldsymbol{a}\cdot\boldsymbol{b}=0$ 可能是由于 $\boldsymbol{a}=\boldsymbol{0}$ 或 $\boldsymbol{b}=\boldsymbol{0}$，也可能是 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 均为非零向量且互相垂直．

!!! note "记号"

    $\boldsymbol{a}\cdot\boldsymbol{a}$ 常常记作 $\boldsymbol{a}^2$．

### 数量积的运算律 { #dot-product-laws }

!!! note "数量积的运算律"

    对于向量 $\boldsymbol{a}$，$\boldsymbol{b}$，$\boldsymbol{c}$ 和实数 $\lambda$，有

    1. 交换律：

        $$
        \boldsymbol{a}\cdot\boldsymbol{b}=\boldsymbol{b}\cdot\boldsymbol{a};
        $$

    2. 对数乘的结合律：

        $$
        \left(\lambda\boldsymbol{a}\right)\cdot\boldsymbol{b}=\lambda\left(\boldsymbol{a}\cdot\boldsymbol{b}\right)=\boldsymbol{a}\cdot\left(\lambda\boldsymbol{b}\right);
        $$

    3. 对向量加法的分配律：

        $$
        \left(\boldsymbol{a}+\boldsymbol{b}\right)\cdot\boldsymbol{c}=\boldsymbol{a}\cdot\boldsymbol{c}+\boldsymbol{b}\cdot\boldsymbol{c}; \\
        \boldsymbol{a}\cdot\left(\boldsymbol{b}+\boldsymbol{c}\right)=\boldsymbol{a}\cdot\boldsymbol{b}+\boldsymbol{a}\cdot\boldsymbol{c}.
        $$

!!! question "思考"

    向量的数量积之间是否满足结合律 $\boldsymbol{a}\cdot\left(\boldsymbol{b}\cdot\boldsymbol{c}\right)=\left(\boldsymbol{a}\cdot\boldsymbol{b}\right)\cdot\boldsymbol{c}$？

    ??? info "答案"

        不满足结合律．$\boldsymbol{a}\cdot\left(\boldsymbol{b}\cdot\boldsymbol{c}\right)=\left(\boldsymbol{b}\cdot\boldsymbol{c}\right)\boldsymbol{a}$ 是与 $\boldsymbol{a}$ 共线的向量，而 $\left(\boldsymbol{a}\cdot\boldsymbol{b}\right)\cdot\boldsymbol{c}=\left(\boldsymbol{a}\cdot\boldsymbol{b}\right)\boldsymbol{c}$ 是与 $\boldsymbol{c}$ 共线的向量；当 $\boldsymbol{a}$ 与 $\boldsymbol{c}$ 不共线且这两个数量积都不为零时，两者不相等．

        例如，取非零向量 $\boldsymbol{a}=\boldsymbol{b}$ 且 $\boldsymbol{a}\perp\boldsymbol{c}$，则 $\boldsymbol{a}\cdot\left(\boldsymbol{b}\cdot\boldsymbol{c}\right)=\boldsymbol{0}$，而 $\left(\boldsymbol{a}\cdot\boldsymbol{b}\right)\cdot\boldsymbol{c}=\left\lvert\boldsymbol{a}\right\rvert^2\boldsymbol{c}\ne\boldsymbol{0}$．

---

## 平面向量基本定理 { #plane-vector-basis-theorem }

!!! note "平面向量基本定理"

    如果 $\boldsymbol{e}_1$，$\boldsymbol{e}_2$ 是同一平面内的两个不共线向量，那么对于这一平面内的任一向量 $\boldsymbol{a}$，有且只有一对实数 $\lambda_1$，$\lambda_2$，使

    $$
    \boldsymbol{a}=\lambda_1\boldsymbol{e}_1+\lambda_2\boldsymbol{e}_2.
    $$

!!! note "基底的定义"

    若 $\boldsymbol{e}_1$，$\boldsymbol{e}_2$ 不共线，我们把 $\left\{\boldsymbol{e}_1,\boldsymbol{e}_2\right\}$ 叫做表示这一平面内所有向量的一个**基底**，其中 $\boldsymbol{e}_1$，$\boldsymbol{e}_2$ 称为**基向量**．

    同一平面内任意两个不共线的向量都可以作为基底．

下图中，向量 $\boldsymbol{a}$ 可以表示为 $\boldsymbol{e}_1$ 与 $\boldsymbol{e}_2$ 的线性组合 $\boldsymbol{a}=\lambda_1\boldsymbol{e}_1+\lambda_2\boldsymbol{e}_2$：

``` asy align="center"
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

[^1]: 这里的平行符号按照中国习惯为斜杠 $\operatorname{/\!/}$，国际标准为竖杠 $\mathbin{\|}$．
[^2]: 式中 $\exists!$ 表示“存在唯一一个”，形式化地，可以被拆分为两个量词：$\exists! x\,P(x)\;\equiv\;\exists x\bigl(P(x)\land \forall y(P(y)\rightarrow y=x)\bigr)$．
