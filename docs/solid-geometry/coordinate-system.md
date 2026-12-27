# 右手直角坐标系

## 空间向量的正交分解

在空间中取三个两两垂直的单位向量 $\boldsymbol{i}$，$\boldsymbol{j}$，$\boldsymbol{k}$．它们不共面，因此由[空间向量基本定理](vectors.md#space-vector-basis-theorem)，任意空间向量都可以唯一地表示为这三个向量的线性组合．

!!! note "空间向量的正交分解"

    将空间向量 $\boldsymbol{a}$ 唯一表示为

    $$
    \boldsymbol{a}=x\boldsymbol{i}+y\boldsymbol{j}+z\boldsymbol{k}
    $$

    的形式，称为 $\boldsymbol{a}$ 在三个两两垂直的单位向量方向上的**正交分解**．其中 $x\boldsymbol{i}$，$y\boldsymbol{j}$，$z\boldsymbol{k}$ 分别是沿这三个方向的分量，$x,y,z\in\mathbb{R}$．

由单位向量的正交性及数量积的运算律，分解系数满足

$$
x=\boldsymbol{a}\cdot\boldsymbol{i},\qquad
y=\boldsymbol{a}\cdot\boldsymbol{j},\qquad
z=\boldsymbol{a}\cdot\boldsymbol{k}.
$$

即使 $\boldsymbol{a}=\boldsymbol{0}$，分解仍然成立，此时 $x=y=z=0$．

---

## 空间直角坐标系与向量的坐标

!!! note "空间直角坐标系的定义"

    在空间中取定一点 $O$ 作为**原点**，过 $O$ 作三条两两垂直的数轴，分别称为 $x$ 轴、$y$ 轴和 $z$ 轴；取沿三轴正方向的单位向量 $\boldsymbol{i}$，$\boldsymbol{j}$，$\boldsymbol{k}$．由原点和这三条数轴构成的坐标系称为**空间直角坐标系**，记作 $Oxyz$．三条轴采用相同的单位长度．由任意两条坐标轴确定的平面称为**坐标平面**，分别为 $xOy$ 平面、$yOz$ 平面和 $zOx$ 平面．

    若三轴的正方向满足[右手定则](#right-hand-rule)，则称该坐标系为**右手直角坐标系**．高中数学通常采用右手直角坐标系．

### 右手定则 { #right-hand-rule }

!!! note "右手定则"

    右手四指从 $\boldsymbol{i}$ 的方向沿直角弯向 $\boldsymbol{j}$ 的方向时，大拇指所指的方向是 $\boldsymbol{k}$ 的方向，当且仅当这三个正方向构成右手系．等价地，

    $$
    \boldsymbol{i}\times\boldsymbol{j}=\boldsymbol{k},\qquad
    \boldsymbol{j}\times\boldsymbol{k}=\boldsymbol{i},\qquad
    \boldsymbol{k}\times\boldsymbol{i}=\boldsymbol{j}.
    $$

保持原点不变，交换任意两个坐标轴（连同各自的正方向），所得坐标系是左手系．左手系仍可进行坐标运算，但以上叉乘关系不再成立．

### 点与向量的坐标

!!! note "点与向量的坐标"

    在给定的空间直角坐标系中，若点 $P$ 的位置向量满足

    $$
    \overrightarrow{OP}=x\boldsymbol{i}+y\boldsymbol{j}+z\boldsymbol{k},
    $$

    则有序三元组 $\left(x,y,z\right)$ 称为点 $P$ 的**坐标**，记作 $P\left(x,y,z\right)$；$x$、$y$、$z$ 分别称为横坐标、纵坐标和竖坐标．原点的坐标为 $O\left(0,0,0\right)$．

    一般地，若 $\boldsymbol{a}=x\boldsymbol{i}+y\boldsymbol{j}+z\boldsymbol{k}$，则有序三元组 $\left(x,y,z\right)$ 称为向量 $\boldsymbol{a}$ 的**坐标**，记作 $\boldsymbol{a}=\left(x,y,z\right)$．特别地，$\boldsymbol{i}=\left(1,0,0\right)$，$\boldsymbol{j}=\left(0,1,0\right)$，$\boldsymbol{k}=\left(0,0,1\right)$，$\boldsymbol{0}=\left(0,0,0\right)$．

在给定坐标系中，每个点和每个向量都分别与一个有序三元组一一对应．向量的坐标与表示它的有向线段的起点无关；点的坐标取决于原点的位置．

下图用绿色箭头依次表示 $x\boldsymbol{i}$、$y\boldsymbol{j}$、$z\boldsymbol{k}$，蓝色箭头表示它们的和 $\overrightarrow{OP}$；图示取三个坐标均为正的情形：

``` asy align="center" timeout="20"
settings.render = 4;
import three;
size(12cm);
usepackage("amsmath");
currentprojection=orthographic(-5, 8, 5);
triple O = (0, 0, 0), X = (3, 0, 0), Y = (0, 2, 0), Z = (0, 0, 2.5);
triple Q = X + Y, P = Q + Z;
draw(O--1.18X, gray+1bp, Arrow3);
draw(O--1.2Y, gray+1bp, Arrow3);
draw(O--1.15Z, gray+1bp, Arrow3);
draw(Y--Q, dashed+gray);
draw(Z--P, dashed+gray);
draw(O--X, darkgreen+1.5bp, Arrow3);
draw(X--Q, darkgreen+1.5bp, Arrow3);
draw(Q--P, darkgreen+1.5bp, Arrow3);
draw(O--P, blue+2bp, Arrow3);
dot(O); dot(X); dot(Q); dot(P);
label("$O$", O, SE); label("$P(x,y,z)$", P, N);
label("$x\boldsymbol{i}$", (O + X)/2, SW);
label("$y\boldsymbol{j}$", (X + Q)/2, NW);
label("$z\boldsymbol{k}$", (Q + P)/2, W);
label("$\boldsymbol{a}$", (O + P)/2, NE);
label("$x$", 1.18X, NW); label("$y$", 1.2Y, SW); label("$z$", 1.15Z, N);
```

---

## 空间向量的坐标运算 { #vector-coordinate-operations }

!!! note "向量线性运算的坐标表示"

    设 $\boldsymbol{u}=\left(x_1,y_1,z_1\right)$，$\boldsymbol{v}=\left(x_2,y_2,z_2\right)$，$\lambda\in\mathbb{R}$，则

    $$
    \boldsymbol{u}+\boldsymbol{v}=\left(x_1+x_2,y_1+y_2,z_1+z_2\right),\qquad
    \boldsymbol{u}-\boldsymbol{v}=\left(x_1-x_2,y_1-y_2,z_1-z_2\right),
    $$

    $$
    \lambda\boldsymbol{u}=\left(\lambda x_1,\lambda y_1,\lambda z_1\right).
    $$

    即向量加减法和数乘分别对相应坐标进行加减法和数乘．

    ??? note "证明"

        由正交分解的唯一性和向量的线性运算律，

        $$
        \boldsymbol{u}\pm\boldsymbol{v}
        =\left(x_1\pm x_2\right)\boldsymbol{i}
        +\left(y_1\pm y_2\right)\boldsymbol{j}
        +\left(z_1\pm z_2\right)\boldsymbol{k},
        $$

        $$
        \lambda\boldsymbol{u}=\lambda x_1\boldsymbol{i}+\lambda y_1\boldsymbol{j}+\lambda z_1\boldsymbol{k}.
        $$

!!! note "两点确定的向量的坐标"

    若 $A\left(x_1,y_1,z_1\right)$，$B\left(x_2,y_2,z_2\right)$，则

    $$
    \overrightarrow{AB}=\left(x_2-x_1,y_2-y_1,z_2-z_1\right).
    $$

    即一个向量的坐标等于表示它的有向线段的终点坐标减去起点坐标．

    ??? note "证明"

        由 $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$ 和向量减法的坐标表示，即得结论．

!!! note "数量积的坐标表示"

    设 $\boldsymbol{u}=\left(x_1,y_1,z_1\right)$，$\boldsymbol{v}=\left(x_2,y_2,z_2\right)$，则

    $$
    \boldsymbol{u}\cdot\boldsymbol{v}=x_1x_2+y_1y_2+z_1z_2.
    $$

    ??? note "证明"

        三个基向量的模均为 $1$，且两两垂直．将 $\boldsymbol{u}$ 和 $\boldsymbol{v}$ 的正交分解代入数量积并展开，交叉项均为 $0$，即得结论．

!!! note "叉乘的坐标表示"

    在右手直角坐标系中，设 $\boldsymbol{u}=\left(x_1,y_1,z_1\right)$，$\boldsymbol{v}=\left(x_2,y_2,z_2\right)$，则

    $$
    \boldsymbol{u}\times\boldsymbol{v}
    =\left(y_1z_2-z_1y_2,z_1x_2-x_1z_2,x_1y_2-y_1x_2\right).
    $$

    ??? note "证明"

        展开 $\left(x_1\boldsymbol{i}+y_1\boldsymbol{j}+z_1\boldsymbol{k}\right)\times\left(x_2\boldsymbol{i}+y_2\boldsymbol{j}+z_2\boldsymbol{k}\right)$，利用叉乘的分配律、反交换律和右手系的三个基向量叉乘关系，合并相应基向量的系数，即得结论．

叉乘的坐标公式也可借助形式行列式记忆，按第一行展开即可得到对应的基向量线性组合：

$$
\boldsymbol{u}\times\boldsymbol{v}
=\begin{vmatrix}
\boldsymbol{i}&\boldsymbol{j}&\boldsymbol{k}\\
x_1&y_1&z_1\\
x_2&y_2&z_2
\end{vmatrix}.
$$

---

## 几何量与位置关系

!!! note "模与两点间距离的坐标公式"

    对于 $\boldsymbol{u}=\left(x,y,z\right)$，其模为

    $$
    \left\lvert\boldsymbol{u}\right\rvert=\sqrt{x^2+y^2+z^2}.
    $$

    对于 $A\left(x_1,y_1,z_1\right)$，$B\left(x_2,y_2,z_2\right)$，两点间的距离为

    $$
    \left\lvert AB\right\rvert
    =\sqrt{\left(x_2-x_1\right)^2+\left(y_2-y_1\right)^2+\left(z_2-z_1\right)^2}.
    $$

    特别地，$P\left(x,y,z\right)$ 到原点的距离为 $\left\lvert OP\right\rvert=\sqrt{x^2+y^2+z^2}$．

    ??? note "证明"

        由 $\left\lvert\boldsymbol{u}\right\rvert^2=\boldsymbol{u}\cdot\boldsymbol{u}=x^2+y^2+z^2$，取非负平方根得模的公式．再代入 $\overrightarrow{AB}$ 的坐标，即得距离公式．

!!! note "垂直与夹角的坐标公式"

    对于 $\boldsymbol{u}=\left(x_1,y_1,z_1\right)$，$\boldsymbol{v}=\left(x_2,y_2,z_2\right)$，有

    $$
    \boldsymbol{u}\cdot\boldsymbol{v}=0
    \Longleftrightarrow x_1x_2+y_1y_2+z_1z_2=0.
    $$

    当两个向量均非零时，上式等价于 $\boldsymbol{u}\perp\boldsymbol{v}$；若夹角为 $\theta$，则

    $$
    \cos\theta
    =\frac{x_1x_2+y_1y_2+z_1z_2}
    {\sqrt{x_1^2+y_1^2+z_1^2}\sqrt{x_2^2+y_2^2+z_2^2}}.
    $$

    ??? note "证明"

        由数量积的坐标公式及 $\boldsymbol{u}\cdot\boldsymbol{v}=\left\lvert\boldsymbol{u}\right\rvert\left\lvert\boldsymbol{v}\right\rvert\cos\theta$，在两个向量均非零时除以两模之积，即得夹角公式及垂直条件．若有零向量，数量积仍为 $0$，但夹角无定义．

!!! note "平行与共面的坐标判定"

    设 $\boldsymbol{u}=\left(x_1,y_1,z_1\right)$，$\boldsymbol{v}=\left(x_2,y_2,z_2\right)$．当 $\boldsymbol{u}$，$\boldsymbol{v}$ 均非零时，二者平行当且仅当存在 $\lambda\in\mathbb{R}$ 使 $\boldsymbol{u}=\lambda\boldsymbol{v}$，即三个相应坐标都满足同一比例关系；等价地，$\boldsymbol{u}\times\boldsymbol{v}=\boldsymbol{0}$．

    任意三个空间向量 $\boldsymbol{u}$，$\boldsymbol{v}$，$\boldsymbol{w}$ 共面，当且仅当其混合积为零：

    $$
    \left(\boldsymbol{u}\times\boldsymbol{v}\right)\cdot\boldsymbol{w}=0.
    $$

    ??? note "证明"

        当 $\boldsymbol{u}$，$\boldsymbol{v}$ 不共线时，$\boldsymbol{u}\times\boldsymbol{v}$ 是它们所张成平面的法向量，因此混合积为零当且仅当 $\boldsymbol{w}$ 在该平面内．若 $\boldsymbol{u}$，$\boldsymbol{v}$ 共线（包括零向量的情形），叉乘为零，而三个向量总能置于同一平面内．

!!! note "平行六面体的体积"

    三个向量 $\boldsymbol{u}$，$\boldsymbol{v}$，$\boldsymbol{w}$ 张成的平行六面体体积为

    $$
    V=\left\lvert\left(\boldsymbol{u}\times\boldsymbol{v}\right)\cdot\boldsymbol{w}\right\rvert.
    $$

    若三个向量共面，体积为 $0$．

    ???+ note "证明"

        我们从几何意义的角度说明这一结论．

        平行六面体本身是一个（斜）四棱柱，因此有四棱柱的体积公式：

        $$
        V = Sh
        $$

        而 $\boldsymbol{u}\times\boldsymbol{v}$ 是底面的法向量，其模为底面积 $S$；$\boldsymbol{w}$ 在法向量方向的投影即为高 $h$，因此体积为两者之积．

---

## 建立坐标系的方法

在立体几何问题中建立右手直角坐标系时，可按以下步骤进行：

1. 选取合适的点作为原点；
2. 沿已有的两两垂直的棱或辅助直线确定三条坐标轴，并选取相同的单位长度；
3. 选定各轴正方向，使它们满足右手定则；
4. 写出相关点的坐标，并核对其方向和位置．

然而，处理等腰四面体与正四面体时，存在一种略有技巧的建系方法，并不常规地选择已有的棱作为坐标轴：

### 等腰四面体与正四面体

对棱分别相等的四面体称为**等腰四面体**．其四个顶点可以看作某个长方体中互不由棱相连的四个顶点．以长方体的一个顶点 $A$ 为原点，沿三条互相垂直的棱建立右手直角坐标系，适当标记其余顶点，可设

$$
A\left(0,0,0\right),\quad B\left(p,q,0\right),\quad
C\left(p,0,r\right),\quad D\left(0,q,r\right),
\qquad p,q,r>0.
$$

于是 $AB=CD=\sqrt{p^2+q^2}$，$AC=BD=\sqrt{p^2+r^2}$，$AD=BC=\sqrt{q^2+r^2}$，对棱相等的关系直接体现在坐标中．建系时应先依据已知棱长确定 $p,q,r$，再选取三条坐标轴的正方向；坐标轴沿长方体的棱，而不必沿四面体的棱．

**正四面体**的六条棱相等，此时可取 $p=q=r$，即把正四面体的四个顶点看作正方体中互不由棱相连的四个顶点．若正四面体的棱长为 $a$，则正方体的棱长为 $a/\sqrt{2}$．

下图中，蓝色线段连接等腰四面体的四个顶点，浅灰色线段为容纳它的长方体；棱 $AC$ 用蓝色虚线标出，以便与外框区分．当 $p=q=r$ 时，外框成为正方体，内部的四面体成为正四面体：

``` asy align="center" timeout="20"
settings.render = 4;
import three;
size(12cm);
usepackage("amsmath");
currentprojection=orthographic(-5, -9, -5);
triple A = (0, 0, 0), X = (3, 0, 0), Y = (0, 2, 0), Z = (0, 0, 2.6);
triple B = X + Y, C = X + Z, D = Y + Z, T = X + Y + Z;
draw(A--X--B--Y--cycle, gray+dashed+0.8bp);
draw(Z--C--T--D--cycle, gray+dashed+0.8bp);
draw(A--(X * 1.2), gray+2bp, Arrow3(4mm));
draw(A--(Y * 1.2), gray+2bp, Arrow3(4mm));
draw(A--(Z * 1.2), gray+2bp, Arrow3(4mm));
draw(A--Z, gray+dashed+0.8bp);
draw(X--C, gray+dashed+0.8bp);
draw(Y--D, gray+dashed+0.8bp);
draw(B--T, gray+dashed+0.8bp);
draw(B--D, blue+1bp);
draw(A--B, blue+1.5bp);
draw(A--C, blue+dashed+1.2bp);
draw(A--D, blue+1.5bp);
draw(B--C, blue+1.5bp);
draw(C--D, blue+1.5bp);
dot(A); dot(B); dot(C); dot(D);
label("$A(0,0,0)$", A - (0,0,0.2), S);
label("$B(p,q,0)$", B, S);
label("$C(p,0,r)$", C, NE);
label("$D(0,q,r)$", D, NW);
label("$x$", X * 1.2, E); label("$y$", Y * 1.2, SW); label("$z$", Z * 1.2, N);
```
