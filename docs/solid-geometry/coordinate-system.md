# 右手直角坐标系

## 坐标系的建立

!!! note "右手直角坐标系的定义"

    在空间中取定一点 $O$，称为**原点**，并选取三条两两垂直且交于 $O$ 的直线．在三条直线上分别取单位向量

    $$
    \boldsymbol{i},\quad\boldsymbol{j},\quad\boldsymbol{k},
    $$

    规定三条直线的正方向分别是 $\boldsymbol{i},\boldsymbol{j},\boldsymbol{k}$ 的方向，则得到三条**坐标轴**．通常记

    $$
    Ox,\quad Oy,\quad Oz,
    $$

    分别为 $x$ 轴、$y$ 轴、$z$ 轴．由任意两个坐标轴确定的平面称为**坐标平面**，即 $xOy$ 平面、$yOz$ 平面和 $zOx$ 平面．

    由原点、坐标轴和单位基向量共同构成的空间坐标系称为**直角坐标系**；如果三个单位基向量的正方向满足[右手定则](#right-hand-rule)，则称为**右手直角坐标系**．

!!! note "基向量的性质"

    右手直角坐标系中，基向量满足

    $$
    \left\lvert\boldsymbol{i}\right\rvert=\left\lvert\boldsymbol{j}\right\rvert=\left\lvert\boldsymbol{k}\right\rvert=1,
    $$

    并且

    $$
    \boldsymbol{i}\cdot\boldsymbol{j}
    =\boldsymbol{j}\cdot\boldsymbol{k}
    =\boldsymbol{k}\cdot\boldsymbol{i}
    =0,\qquad
    \boldsymbol{i}\times\boldsymbol{j}=\boldsymbol{k}.
    $$

---

## 点的坐标与向量的坐标

!!! note "点与向量的坐标"

    对于空间中的点 $P$，设向量 $\overrightarrow{OP}$ 可以唯一表示为

    $$
    \overrightarrow{OP}=x\boldsymbol{i}+y\boldsymbol{j}+z\boldsymbol{k},
    $$

    则有序三元组 $\left(x,y,z\right)$ 称为点 $P$ 在该右手直角坐标系中的坐标，记为 $P\left(x,y,z\right)$．其中，$x,y,z$ 分别称为点 $P$ 的横坐标、纵坐标和竖坐标．

    反过来，任意有序三元组 $\left(x,y,z\right)$ 都唯一对应空间中的一个点．原点的坐标为 $\left(0,0,0\right)$．

    一般地，任意向量 $\boldsymbol{v}$ 的坐标是其沿三个坐标轴正方向分量组成的有序三元组．

!!! note "两点确定的向量的坐标"

    若点 $A,B$ 的坐标分别为

    $$
    A\left(x_1,y_1,z_1\right),\qquad B\left(x_2,y_2,z_2\right),
    $$

    则

    $$
    \overrightarrow{AB}
    =\left(x_2-x_1\right)\boldsymbol{i}
    +\left(y_2-y_1\right)\boldsymbol{j}
    +\left(z_2-z_1\right)\boldsymbol{k},
    $$

    因此可记

    $$
    \overrightarrow{AB}=\left(x_2-x_1,y_2-y_1,z_2-z_1\right).
    $$

---

## 右手定则 { #right-hand-rule }

!!! note "右手定则"

    判断坐标系是否为右手系时，通常使用右手定则：

    1. 右手的四指从 $\boldsymbol{i}$ 的正方向弯向 $\boldsymbol{j}$ 的正方向；
    2. 大拇指的指向即为 $\boldsymbol{k}$ 的正方向．

!!! note "右手直角坐标系的叉乘关系"

    等价地，右手直角坐标系满足

    $$
    \boldsymbol{i}\times\boldsymbol{j}=\boldsymbol{k},\qquad
    \boldsymbol{j}\times\boldsymbol{k}=\boldsymbol{i},\qquad
    \boldsymbol{k}\times\boldsymbol{i}=\boldsymbol{j}.
    $$

若只交换任意两个坐标轴，所得坐标系便是左手系．左手系中仍然可以进行坐标运算，但叉乘的方向与右手系相反．高中数学通常采用右手直角坐标系．

---

## 常用坐标运算

!!! note "常用坐标运算"

    设

    $$
    \boldsymbol{u}=\left(x_1,y_1,z_1\right),\qquad
    \boldsymbol{v}=\left(x_2,y_2,z_2\right),
    $$

    则向量的和、数乘、数量积与叉乘分别满足

    $$
    \boldsymbol{u}+\boldsymbol{v}
    =\left(x_1+x_2,y_1+y_2,z_1+z_2\right),
    $$

    $$
    \lambda\boldsymbol{u}
    =\left(\lambda x_1,\lambda y_1,\lambda z_1\right),
    $$

    $$
    \boldsymbol{u}\cdot\boldsymbol{v}
    =x_1x_2+y_1y_2+z_1z_2,
    $$

    以及

    $$
    \boldsymbol{u}\times\boldsymbol{v}
    =\begin{pmatrix}
    y_1z_2-z_1y_2\\
    z_1x_2-x_1z_2\\
    x_1y_2-y_1x_2
    \end{pmatrix}.
    $$

叉乘也可以借助行列式记忆：

$$
\boldsymbol{u}\times\boldsymbol{v}
=\det\begin{pmatrix}
\boldsymbol{i}&\boldsymbol{j}&\boldsymbol{k}\\
x_1&y_1&z_1\\
x_2&y_2&z_2
\end{pmatrix}.
$$

---

## 基本几何量

### 两点间距离

!!! note "两点间距离公式"

    对于点 $A\left(x_1,y_1,z_1\right)$ 与 $B\left(x_2,y_2,z_2\right)$，

    $$
    \left\lvert AB\right\rvert
    =\sqrt{\left(x_2-x_1\right)^2
    +\left(y_2-y_1\right)^2
    +\left(z_2-z_1\right)^2}.
    $$

    特别地，点 $P\left(x,y,z\right)$ 到原点的距离为

    $$
    \left\lvert OP\right\rvert=\sqrt{x^2+y^2+z^2}.
    $$

### 向量夹角

!!! note "向量夹角的坐标公式"

    设 $\boldsymbol{u},\boldsymbol{v}$ 均为非零向量，夹角为 $\theta$，则

    $$
    \cos\theta
    =\dfrac{\boldsymbol{u}\cdot\boldsymbol{v}}
    {\left\lvert\boldsymbol{u}\right\rvert\left\lvert\boldsymbol{v}\right\rvert}
    =\dfrac{x_1x_2+y_1y_2+z_1z_2}
    {\sqrt{x_1^2+y_1^2+z_1^2}\sqrt{x_2^2+y_2^2+z_2^2}}.
    $$

    因此，

    $$
    \boldsymbol{u}\perp\boldsymbol{v}
    \Longleftrightarrow
    x_1x_2+y_1y_2+z_1z_2=0.
    $$

### 平行与共面

!!! note "平行与共面的判定"

    非零向量 $\boldsymbol{u},\boldsymbol{v}$ 平行当且仅当存在实数 $\lambda$，使得

    $$
    \boldsymbol{u}=\lambda\boldsymbol{v}.
    $$

    等价地，

    $$
    \boldsymbol{u}\times\boldsymbol{v}=\boldsymbol{0}.
    $$

    三个向量共面当且仅当它们的混合积为零：

    $$
    \left(\boldsymbol{u}\times\boldsymbol{v}\right)\cdot\boldsymbol{w}=0.
    $$

!!! note "平行六面体的体积"

    三个向量 $\boldsymbol{u},\boldsymbol{v},\boldsymbol{w}$ 张成的平行六面体体积为

    $$
    V=\left\lvert\left(\boldsymbol{u}\times\boldsymbol{v}\right)\cdot\boldsymbol{w}\right\rvert.
    $$

---

## 建立坐标系时的注意事项

在立体几何问题中建立右手直角坐标系时，应优先选择已有的相互垂直的直线．具体可按以下步骤进行：

1. 选取一个合适的顶点作为原点；
2. 使每条坐标轴沿已经存在的互相垂直的棱或辅助直线；
3. 选定各坐标轴的正方向，保证三个正方向满足右手定则；
4. 写出相关点的坐标，并检查坐标是否符合取向．

坐标轴的正方向可以任意选择，但不能随意破坏右手定则．例如，若取定了 $Ox$ 轴和 $Oy$ 轴的正方向，则 $Oz$ 轴的正方向应满足

$$
\boldsymbol{i}\times\boldsymbol{j}=\boldsymbol{k}.
$$

在具有特定位置关系的棱锥、棱柱或正多面体中，合理地选取原点和坐标轴，通常可以使大部分顶点的坐标取零或整数，从而减少计算量．
