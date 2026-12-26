# 空间向量基础

[平面向量](../plane-geometry/vectors.md)的概念和运算只依赖于向量的模与方向，并不依赖于向量画在某个固定平面内．因此，研究空间向量时，许多定义和规律可以直接参考平面向量．

## 从平面到空间

!!! note "空间向量与共面向量"

    空间中既有大小又有方向的量称为**空间向量**．空间向量仍用有向线段表示，模、零向量、单位向量及向量相等的含义与平面向量一致：向量与起点无关，平移后模和方向都不变；模和方向都相同的两个向量相等．

    把若干向量平移到共同起点后，若它们的终点都在同一平面内，则称这些向量为**共面向量**．任意两个向量共面；两个不共线的向量平移到共同起点后，确定唯一一个平面．

平面向量基本定理可以直接用于空间中的任意一个平面：

!!! note "平面内的唯一表示"

    设 $\boldsymbol{a}$，$\boldsymbol{b}$ 不共线，把它们平移到同一起点 $O$，并记 $\overrightarrow{OA}=\boldsymbol{a}$，$\overrightarrow{OB}=\boldsymbol{b}$．点 $P$ 在平面 $OAB$ 内，当且仅当存在唯一一对实数 $x$，$y$，使

    $$
    \overrightarrow{OP}=x\overrightarrow{OA}+y\overrightarrow{OB}.
    $$

    也就是说，与 $\boldsymbol{a}$，$\boldsymbol{b}$ 共面的任一向量 $\boldsymbol{p}$ 都可以唯一地写成

    $$
    \boldsymbol{p}=x\boldsymbol{a}+y\boldsymbol{b}.
    $$

因此，平面向量基本定理中关于**基底**、**基向量**和表示唯一性的讨论，都可以在空间中任取一个平面后照常使用．

``` asy align="center"
size(11cm);
usepackage("amsmath");
pair O = (0, 0), A = (2.8, 0.25), B = (1.0, 1.05), C = (-0.35, 2.25), P = A + B, Q = B + C / 2;
path plane = O--A--P--B--cycle;
path plane2 = O--B--Q--(C / 2)--cycle;
fill(plane, lightgray+opacity(0.3));
fill(plane2, lightgray+opacity(0.3));
draw(plane, gray+0.6bp);
draw(plane2, gray+0.6bp);
draw(A--P, dashed+gray);
draw(B--P, dashed+gray);
draw(O--A, blue+1bp, Arrow(2mm));
draw(O--B, red+1bp, Arrow(2mm));
draw(O--P, darkgreen+1.2bp, Arrow(2mm));
draw(O--Q, darkgreen+1.2bp, Arrow(2mm));
draw(O--C, black+1bp, Arrow(2mm));
dot(O); dot(A); dot(B); dot(P); dot(C);
label("$O$", O, SW);
label("$A$", A, SE);
label("$B$", B, NW);
label("$C$", C, NW);
label("$P$", P, N);
label("$Q$", Q, NW);
label("$\boldsymbol{a}$", (O + A)/2, S);
label("$\boldsymbol{b}$", (O + B)/2, NW);
label("$\boldsymbol{a}+\boldsymbol{b}$", P, SE);
label("$\boldsymbol{b}+\frac{1}{2}\boldsymbol{c}$", Q + (0.1, 0), SE);
label("$\boldsymbol{c}$", (O + C)/2, W);
label("$\alpha$", (2.4, 1.0));
label("$\beta$", (0.3, 1.4));
```

图中，$\boldsymbol{a}$ 与 $\boldsymbol{b}$ 张成平面 $\alpha$，$\overrightarrow{OP}=\boldsymbol{a}+\boldsymbol{b}$ 位于 $\alpha$ 内；$\boldsymbol{b}$ 与 $\boldsymbol{c}$ 张成另一个平面 $\beta$，$\overrightarrow{OQ}=\boldsymbol{b}+\frac{1}{2}\boldsymbol{c}$ 位于 $\beta$ 内．

但 $\boldsymbol{c}$ 不在 $\alpha$ 内，因此不可能仅用 $\boldsymbol{a}$，$\boldsymbol{b}$ 表示 $\boldsymbol{c}$．

---

## 空间向量基本定理 { #space-vector-basis-theorem }

两个不共线的向量只能表示它们所张成平面内的向量．若再取一个不在该平面内的向量，就可以表示空间中的任意向量：

!!! note "空间向量基本定理"

    若空间向量 $\boldsymbol{a}$，$\boldsymbol{b}$，$\boldsymbol{c}$ 不共面，则对任意空间向量 $\boldsymbol{p}$，存在唯一一组实数 $x$，$y$，$z$，使

    $$
    \boldsymbol{p}=x\boldsymbol{a}+y\boldsymbol{b}+z\boldsymbol{c}.
    $$

    这三个不共面的向量构成空间的一组**基底**，其中每个向量称为**基向量**；$x$，$y$，$z$ 称为 $\boldsymbol{p}$ 在这组基底下的**坐标**．

例如，上图中的 $\boldsymbol{a}$，$\boldsymbol{b}$，$\boldsymbol{c}$ 不共面，因此它们可以组成一组基底；仅有 $\boldsymbol{a}$，$\boldsymbol{b}$ 时，无法表示平面 $\alpha$ 外的向量．

与[定比分点公式](../plane-geometry/vectors.md#section-formula)引出的推论类似，在空间中有：

!!! note "空间中四点共面的判定"

    设 $A$，$B$，$C$，$D$ 是空间内不同的四点，则 $A$，$B$，$C$，$D$ 共面的充要条件是存在不全为零的实数 $a,b,c,d$，使得 $a+b+c+d=0$ 且

    $$
    a\overrightarrow{OA}+b\overrightarrow{OB}+c\overrightarrow{OC}+d\overrightarrow{OD}=\boldsymbol{0}.
    $$

---

## 线性运算与共线

任取空间向量 $\boldsymbol{a}$，$\boldsymbol{b}$．把它们平移到共同起点后，这两个向量总在一个平面内；若它们不共线，这个平面是唯一的，若它们共线，则可以任取一个包含它们的平面．向量的加法、减法和数乘都可以在这个平面内按平面向量的定义进行，所以

- 向量加法的交换律、结合律以及数乘的运算律全部保持不变；
- 由这些运算律推出的向量恒等式在空间中仍然成立；
- 含零向量、相反向量和单位向量的等式也不因空间方向增多而改变．

**共线向量**的判定也只涉及一个方向，因而[定比分点公式和三点共线的判断](../plane-geometry/vectors.md#section-formula)对空间中的点仍然成立．

---

## 数量积与投影

两个非零空间向量的**夹角**，仍是把它们平移到共同起点后，在它们所确定的平面内所成的 $0\leqslant\theta\leqslant\pi$ 的角．

因此，**数量积**的定义、零向量与任意向量的数量积为 $0$ 的规定，以及其相关性质，在空间中都保持不变．

---

## 平面的法向量 { #plane-normal-vector }

!!! note "平面的法向量的定义"

    与平面 $\alpha$ 内任意非零向量都垂直的非零向量 $\boldsymbol{n}$，称为平面 $\alpha$ 的**法向量**，记作 $\boldsymbol{n}\perp\alpha$．平面的法向量不唯一：若 $\boldsymbol{n}$ 是法向量，则任意非零实数 $\lambda$ 对应的 $\lambda\boldsymbol{n}$ 也是该平面的法向量．

判断一个非零向量是否为平面的法向量，不必逐一检查平面内的所有向量．设 $\boldsymbol{u}$，$\boldsymbol{v}$ 是平面 $\alpha$ 内两个不共线的向量，由平面向量基本定理，平面内任意向量都可以写成 $x\boldsymbol{u}+y\boldsymbol{v}$．因此有如下判定方法：

!!! note "平面的法向量的判定"

    非零向量 $\boldsymbol{n}$ 是平面 $\alpha$ 的法向量，当且仅当 $\boldsymbol{n}$ 与平面 $\alpha$ 内两个不共线的向量 $\boldsymbol{u}$，$\boldsymbol{v}$ 都垂直，即

    $$
    \boldsymbol{n}\cdot\boldsymbol{u}=0,\qquad
    \boldsymbol{n}\cdot\boldsymbol{v}=0.
    $$

对平面内任意向量 $\boldsymbol{w}=x\boldsymbol{u}+y\boldsymbol{v}$，由数量积的分配律可得 $\boldsymbol{n}\cdot\boldsymbol{w}=x\left(\boldsymbol{n}\cdot\boldsymbol{u}\right)+y\left(\boldsymbol{n}\cdot\boldsymbol{v}\right)=0$，这说明只需检验两个不共线的方向．每个平面都有法向量，同一平面的所有法向量互相平行．

!!! note "平面的点法式表示"

    给定空间中的一点 $P$ 和非零向量 $\boldsymbol{n}$，以 $\boldsymbol{n}$ 为法向量且经过 $P$ 的平面唯一确定．空间中的点 $Q$ 在这个平面内，当且仅当

    $$
    \boldsymbol{n}\cdot\overrightarrow{PQ}=0.
    $$

只有法向量时，平面的位置尚未确定；再指定平面内的一点，就能从法向量相同的平行平面中确定唯一一个平面．

---

## 向量的叉乘 { #cross-product }

数量积的结果是数量；空间中还可以定义一种结果为向量的乘法，用来表示两个向量共同确定的平面的垂直方向．

在坐标系中引入叉乘，可以利用行列式快速计算法向量，免去求解三元方程组的麻烦．

!!! note "向量叉乘的定义"

    设非零向量 $\boldsymbol{a}$，$\boldsymbol{b}$ 不共线，夹角为 $\theta$（$0<\theta<\pi$）．它们的**叉乘**（或**向量积**）记作 $\boldsymbol{a}\times\boldsymbol{b}$，规定其模为

    $$
    \left\lvert\boldsymbol{a}\times\boldsymbol{b}\right\rvert
    =\left\lvert\boldsymbol{a}\right\rvert
    \left\lvert\boldsymbol{b}\right\rvert\sin\theta,
    $$

    方向垂直于 $\boldsymbol{a}$，$\boldsymbol{b}$ 所张成的平面，并由右手定则确定：右手四指从 $\boldsymbol{a}$ 的方向沿小于 $\pi$ 的角转向 $\boldsymbol{b}$ 的方向时，大拇指所指的方向就是 $\boldsymbol{a}\times\boldsymbol{b}$ 的方向．若两向量共线或至少有一个是零向量，则规定其叉乘为 $\boldsymbol{0}$．

叉乘的模等于以 $\boldsymbol{a}$，$\boldsymbol{b}$ 为邻边的平行四边形的面积．由于叉乘的结果垂直于两个原向量，当 $\boldsymbol{a}$，$\boldsymbol{b}$ 不共线时，$\boldsymbol{a}\times\boldsymbol{b}$ 是它们所张成平面的一个法向量．交换两向量的顺序，所得叉乘方向相反．

!!! note "向量叉乘的运算律"

    对任意空间向量 $\boldsymbol{a}$，$\boldsymbol{b}$，$\boldsymbol{c}$ 和实数 $\lambda$，有

    1. 反交换律：

        $$
        \boldsymbol{a}\times\boldsymbol{b}=-\boldsymbol{b}\times\boldsymbol{a};
        $$

    2. 对数乘的结合律：

        $$
        \left(\lambda\boldsymbol{a}\right)\times\boldsymbol{b}=\lambda\left(\boldsymbol{a}\times\boldsymbol{b}\right);
        $$

    3. 对向量加法的分配律：

        $$
        \boldsymbol{a}\times\left(\boldsymbol{b}+\boldsymbol{c}\right)=\boldsymbol{a}\times\boldsymbol{b}+\boldsymbol{a}\times\boldsymbol{c}; \\
        \left(\boldsymbol{a}+\boldsymbol{b}\right)\times\boldsymbol{c}=\boldsymbol{a}\times\boldsymbol{c}+\boldsymbol{b}\times\boldsymbol{c}.
        $$

可以发现，在[点乘](../plane-geometry/vectors.md#dot-product-laws)中也有形式类似的规律．实际上，这就是它们被称为“乘法”的原因．

叉乘同样不满足结合律，因此，多个向量叉乘时，需要使用括号规定运算顺序．

叉乘还有两个并不显然的规律：

!!! note "叉乘的运算律"

    4. 标量三重积/混合积的循环不变性：

        $$
        \left(\boldsymbol{a}\times\boldsymbol{b}\right)\cdot\boldsymbol{c} = \boldsymbol{a}\cdot\left(\boldsymbol{b}\times\boldsymbol{c}\right);
        $$

    5. 向量三重积公式：

        $$
        \boldsymbol{a}\times\left(\boldsymbol{b}\times\boldsymbol{c}\right) = \left(\boldsymbol{a}\cdot\boldsymbol{c}\right)\boldsymbol{b} - \left(\boldsymbol{a}\cdot\boldsymbol{b}\right)\boldsymbol{c};
        $$

标量三重积可以直观理解为平行六面体的（有向）体积，因此其循环不变性较显然．

向量三重积的几何含义可以理解为：把 $\boldsymbol a$ 在 $\boldsymbol b,\boldsymbol c$ 平面内的投影在平面内旋转 $90^\circ$，并乘上 $\boldsymbol b,\boldsymbol c$ 张成的平行四边形的面积．这个几何解释与等式两侧形式的对应留给读者思考．

上述两个式子也可以利用[空间向量的坐标运算](./coordinate-system.md#vector-coordinate-operations)完成证明．
