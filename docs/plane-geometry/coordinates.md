# 平面向量的坐标表示

## 平面向量的正交分解

在平面内取两个互相垂直的单位向量 $\boldsymbol{i}$，$\boldsymbol{j}$．由[平面向量基本定理](vectors.md#plane-vector-basis-theorem)，任意平面向量 $\boldsymbol{a}$ 都可以唯一表示为 $x\boldsymbol{i}+y\boldsymbol{j}$．

!!! note "平面向量的正交分解"

    将向量 $\boldsymbol{a}$ 唯一表示为

    $$
    \boldsymbol{a}=x\boldsymbol{i}+y\boldsymbol{j}
    $$

    的形式，称为向量 $\boldsymbol{a}$ 在互相垂直的单位向量 $\boldsymbol{i}$，$\boldsymbol{j}$ 方向上的**正交分解**．其中 $x\boldsymbol{i}$，$y\boldsymbol{j}$ 分别是 $\boldsymbol{a}$ 沿这两个方向的分量；$x,y$ 是可正、可负或为零的实数．

由 $\boldsymbol{i}\cdot\boldsymbol{i}=\boldsymbol{j}\cdot\boldsymbol{j}=1$，$\boldsymbol{i}\cdot\boldsymbol{j}=0$ 及数量积的运算律，可直接求得分解系数：

$$
x=\boldsymbol{a}\cdot\boldsymbol{i},\qquad
y=\boldsymbol{a}\cdot\boldsymbol{j}.
$$

也就是说，两个分量分别是 $\boldsymbol{a}$ 在 $\boldsymbol{i}$，$\boldsymbol{j}$ 方向上的投影向量．即使 $\boldsymbol{a}=\boldsymbol{0}$，上述分解仍成立，此时 $x=y=0$．

下图中，蓝色箭头表示 $\boldsymbol{a}$，绿色箭头表示它沿两条坐标轴方向的分量，虚线为辅助线：

``` asy align="center"
size(9cm);
usepackage("amsmath");
pair O = (0, 0), I = (1, 0), J = (0, 1), X = (3.4, 0), A = (3.4, 1.5);
draw((-0.3, 0)--(3.8, 0), gray+1bp, Arrow(2mm));
draw((0, -0.3)--(0, 2.2), gray+1bp, Arrow(2mm));
draw(O--I, gray+1bp, Arrow(2mm));
draw(O--J, gray+1bp, Arrow(2mm));
draw(O--X, darkgreen+1bp, Arrow(2mm));
draw(X--A, darkgreen+1bp, Arrow(2mm));
draw(O--A, blue+2bp, Arrow(2mm));
draw(A--(0, 1.5), dashed+gray);
dot(O); dot(A); dot(X);
label("$O$", O, SW); label("$A(x,y)$", A, NE);
label("$x\boldsymbol{i}$", (O + X)/2, N);
label("$y\boldsymbol{j}$", (X + A)/2, W);
label("$\boldsymbol{a}$", (O + A)/2, NW);
label("$\boldsymbol{i}$", I, S);
label("$\boldsymbol{j}$", J, W);
label("$\boldsymbol{x}$", (3.8, 0), E);
label("$\boldsymbol{y}$", (0, 2.2), N);
```

---

## 平面直角坐标系与向量的坐标

!!! note "平面直角坐标系的定义"

    在平面内取定一点 $O$ 作为**原点**，过 $O$ 作两条互相垂直的数轴，分别称为 $x$ 轴和 $y$ 轴；取沿两轴正方向的单位向量 $\boldsymbol{i}$，$\boldsymbol{j}$．由原点和这两条数轴构成的坐标系称为**平面直角坐标系**，记作 $xOy$．两条轴采用相同的单位长度，通常把 $x$ 轴向右、$y$ 轴向上作为正方向．

!!! note "点与向量的坐标"

    在给定的平面直角坐标系中，若点 $P$ 的位置向量满足

    $$
    \overrightarrow{OP}=x\boldsymbol{i}+y\boldsymbol{j},
    $$

    则有序数对 $\left(x,y\right)$ 称为点 $P$ 的**坐标**，记作 $P\left(x,y\right)$；$x$ 和 $y$ 分别称为横坐标和纵坐标．原点的坐标为 $O\left(0,0\right)$．

    一般地，若向量 $\boldsymbol{a}=x\boldsymbol{i}+y\boldsymbol{j}$，则有序数对 $\left(x,y\right)$ 称为向量 $\boldsymbol{a}$ 的**坐标**，记作 $\boldsymbol{a}=\left(x,y\right)$．特别地，$\boldsymbol{i}=\left(1,0\right)$，$\boldsymbol{j}=\left(0,1\right)$，$\boldsymbol{0}=\left(0,0\right)$．

向量的坐标只由它的大小和方向决定，与表示它的有向线段的起点无关；点的坐标则取决于原点的位置．在给定坐标系中，每个点和每个向量都分别与一个有序数对一一对应．

---

## 平面向量的坐标运算

!!! note "向量线性运算的坐标表示"

    设 $\boldsymbol{a}=\left(x_1,y_1\right)$，$\boldsymbol{b}=\left(x_2,y_2\right)$，$\lambda\in\mathbb{R}$，则有

    $$
    \boldsymbol{a}+\boldsymbol{b}=\left(x_1+x_2,y_1+y_2\right),\qquad
    \boldsymbol{a}-\boldsymbol{b}=\left(x_1-x_2,y_1-y_2\right),\qquad
    \lambda\boldsymbol{a}=\left(\lambda x_1,\lambda y_1\right).
    $$

    使用自然语言描述，就是：

    - 两个向量和的坐标分别等于这两个向量相应坐标的和；
    - 两个向量差的坐标分别等于这两个向量相应坐标的差；
    - 实数与向量的积的坐标等于用这个实数乘原来向量的相应坐标．

    ??? note "证明"

        由正交分解的唯一性及向量线性运算律，有

        $$
        \boldsymbol{a}\pm\boldsymbol{b}
        =\left(x_1\boldsymbol{i}+y_1\boldsymbol{j}\right)
        \pm\left(x_2\boldsymbol{i}+y_2\boldsymbol{j}\right)
        =\left(x_1\pm x_2\right)\boldsymbol{i}
        +\left(y_1\pm y_2\right)\boldsymbol{j},
        $$

        因而加法和减法都是对应坐标相加、相减．同理，

        $$
        \lambda\boldsymbol{a}
        =\lambda\left(x_1\boldsymbol{i}+y_1\boldsymbol{j}\right)
        =\lambda x_1\boldsymbol{i}+\lambda y_1\boldsymbol{j}.
        $$

!!! note "两点确定的向量的坐标"

    若 $A\left(x_1,y_1\right)$，$B\left(x_2,y_2\right)$，则

    $$
    \overrightarrow{AB}=\left(x_2-x_1,y_2-y_1\right).
    $$

    即：一个向量的坐标等于表示此向量的有向线段的终点坐标减去起点坐标．

    ??? note "证明"

        由 $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$ 和向量减法的坐标表示，得到

        $$
        \overrightarrow{AB}
        =\left(x_2,y_2\right)-\left(x_1,y_1\right)
        =\left(x_2-x_1,y_2-y_1\right).
        $$

!!! note "数量积的坐标表示"

    设 $\boldsymbol{a}=\left(x_1,y_1\right)$，$\boldsymbol{b}=\left(x_2,y_2\right)$，则有

    $$
    \boldsymbol{a}\cdot\boldsymbol{b}=x_1x_2+y_1y_2.
    $$

    即：两个向量的数量积等于它们相应坐标的乘积之和．

    ??? note "证明"

        因为 $\boldsymbol{i}\cdot\boldsymbol{i}=\boldsymbol{j}\cdot\boldsymbol{j}=1$，$\boldsymbol{i}\cdot\boldsymbol{j}=\boldsymbol{j}\cdot\boldsymbol{i}=0$，所以由数量积的运算律得

        $$
        \boldsymbol{a}\cdot\boldsymbol{b}
        =\left(x_1\boldsymbol{i}+y_1\boldsymbol{j}\right)
        \cdot\left(x_2\boldsymbol{i}+y_2\boldsymbol{j}\right).
        $$

        展开右边并利用单位向量的正交性，可得

        $$
        \boldsymbol{a}\cdot\boldsymbol{b}
        =x_1x_2\left(\boldsymbol{i}\cdot\boldsymbol{i}\right)
        +x_1y_2\left(\boldsymbol{i}\cdot\boldsymbol{j}\right)
        +y_1x_2\left(\boldsymbol{j}\cdot\boldsymbol{i}\right)
        +y_1y_2\left(\boldsymbol{j}\cdot\boldsymbol{j}\right)
        =x_1x_2+y_1y_2.
        $$

---

## 几何量与位置关系

!!! note "模与两点间距离的坐标公式"

    对于向量 $\boldsymbol{a}=\left(x,y\right)$，其模为

    $$
    \left\lvert\boldsymbol{a}\right\rvert=\sqrt{x^2+y^2}.
    $$

    对于点 $A\left(x_1,y_1\right)$，$B\left(x_2,y_2\right)$，两点间的距离为

    $$
    \left\lvert AB\right\rvert
    =\sqrt{\left(x_2-x_1\right)^2+\left(y_2-y_1\right)^2}.
    $$

    ??? note "证明"

        由 $\left\lvert\boldsymbol{a}\right\rvert^2=\boldsymbol{a}\cdot\boldsymbol{a}=x^2+y^2$，取非负平方根可得模的公式．再将 $\overrightarrow{AB}=\left(x_2-x_1,y_2-y_1\right)$ 代入，利用 $\left\lvert AB\right\rvert=\left\lvert\overrightarrow{AB}\right\rvert$，即得距离公式．

!!! note "垂直与夹角的坐标公式"

    对于 $\boldsymbol{a}=\left(x_1,y_1\right)$，$\boldsymbol{b}=\left(x_2,y_2\right)$，有

    $$
    \boldsymbol{a}\cdot\boldsymbol{b}=0
    \Longleftrightarrow x_1x_2+y_1y_2=0.
    $$

    当两个向量均非零时，上式等价于 $\boldsymbol{a}\perp\boldsymbol{b}$；若两向量的夹角为 $\theta$，则

    $$
    \cos\theta
    =\frac{x_1x_2+y_1y_2}
    {\sqrt{x_1^2+y_1^2}\sqrt{x_2^2+y_2^2}}.
    $$

    ??? note "证明"

        数量积的坐标表示给出 $\boldsymbol{a}\cdot\boldsymbol{b}=x_1x_2+y_1y_2$．两向量均非零时，由数量积的定义，$\boldsymbol{a}\cdot\boldsymbol{b}=\left\lvert\boldsymbol{a}\right\rvert\left\lvert\boldsymbol{b}\right\rvert\cos\theta$；两模之积非零，故数量积为零当且仅当 $\theta=\frac{\pi}{2}$．将数量积和两个模的坐标公式代入并除以两模之积，即得夹角公式．零向量的数量积仍为零，但它与其他向量没有夹角，不能代入夹角公式．
