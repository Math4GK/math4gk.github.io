# 空间向量基础

## 向量的概念

既有大小又有方向的量称为**向量**，也称为**矢量**；只有大小、没有方向的量称为**数量**．线段 $AB$ 的长度记为 $\left\lvert AB\right\rvert$，以 $A$ 为起点、$B$ 为终点的有向线段所表示的向量记为 $\overrightarrow{AB}$，其长度称为向量的模，记为 $\left\lvert\overrightarrow{AB}\right\rvert$．

向量可以平移而不改变其大小和方向，因此通常把大小和方向都相同的有向线段看作同一个向量．例如，若 $\overrightarrow{AB}$ 与 $\overrightarrow{CD}$ 的大小和方向都相同，则

$$
\overrightarrow{AB}=\overrightarrow{CD}.
$$

模为 $0$ 的向量称为**零向量**，记为 $\boldsymbol{0}$；模为 $1$ 的向量称为**单位向量**．方向相反且模相等的两个向量互为**相反向量**，$\boldsymbol{a}$ 的相反向量记为 $-\boldsymbol{a}$．零向量的方向不确定．

对于空间中的点 $O,A$，向量 $\overrightarrow{OA}$ 称为点 $A$ 相对于原点 $O$ 的**位置向量**．固定原点后，空间中的每个点都对应唯一的位置向量，反之亦然．

---

## 向量的加法与减法

向量加法可以用**三角形法则**或**平行四边形法则**定义．对于任意空间向量 $\boldsymbol{a},\boldsymbol{b}$，将 $\boldsymbol{b}$ 平移到 $\boldsymbol{a}$ 的终点处，则从 $\boldsymbol{a}$ 的起点指向平移后 $\boldsymbol{b}$ 的终点的向量就是 $\boldsymbol{a}+\boldsymbol{b}$．

向量加法满足交换律和结合律：

$$
\boldsymbol{a}+\boldsymbol{b}=\boldsymbol{b}+\boldsymbol{a},\qquad
\left(\boldsymbol{a}+\boldsymbol{b}\right)+\boldsymbol{c}
=\boldsymbol{a}+\left(\boldsymbol{b}+\boldsymbol{c}\right).
$$

向量减法定义为加上被减向量的相反向量：

$$
\boldsymbol{a}-\boldsymbol{b}=\boldsymbol{a}+\left(-\boldsymbol{b}\right).
$$

若 $A,B,C$ 是空间中的点，则

$$
\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC},
\qquad
\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}.
$$

这些关系常用于将复杂的向量表示拆分为若干条线段向量，或将首尾相接的向量合并．

---

## 数乘与共线向量

实数 $\lambda$ 与向量 $\boldsymbol{a}$ 的乘积称为**数乘**，记为 $\lambda\boldsymbol{a}$．当 $\boldsymbol{a}\ne\boldsymbol{0}$ 时：

- 若 $\lambda>0$，$\lambda\boldsymbol{a}$ 与 $\boldsymbol{a}$ 同向；
- 若 $\lambda<0$，$\lambda\boldsymbol{a}$ 与 $\boldsymbol{a}$ 反向；
- $\left\lvert\lambda\boldsymbol{a}\right\rvert=\left\lvert\lambda\right\rvert\left\lvert\boldsymbol{a}\right\rvert$．

数乘满足

$$
\lambda\left(\boldsymbol{a}+\boldsymbol{b}\right)
=\lambda\boldsymbol{a}+\lambda\boldsymbol{b},\qquad
\left(\lambda+\mu\right)\boldsymbol{a}
=\lambda\boldsymbol{a}+\mu\boldsymbol{a},\qquad
\lambda\left(\mu\boldsymbol{a}\right)
=\left(\lambda\mu\right)\boldsymbol{a}.
$$

若存在实数 $\lambda$ 使 $\boldsymbol{a}=\lambda\boldsymbol{b}$，则称 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ **共线**（或平行）．零向量与任意向量共线；若两向量均非零，则

$$
\boldsymbol{a}\parallel\boldsymbol{b}
\Longleftrightarrow
\boldsymbol{a}=\lambda\boldsymbol{b}\quad\text{对某个实数 }\lambda.
$$

---

## 空间向量的基本定理

若三个向量 $\boldsymbol{a},\boldsymbol{b},\boldsymbol{c}$ 不共面，则对任意空间向量 $\boldsymbol{p}$，存在唯一的实数 $x,y,z$，使得

$$
\boldsymbol{p}=x\boldsymbol{a}+y\boldsymbol{b}+z\boldsymbol{c}.
$$

这称为空间向量的基本定理．三个不共面的向量称为空间的一组**基底**；其中 $\boldsymbol{a},\boldsymbol{b},\boldsymbol{c}$ 称为基向量，$x,y,z$ 称为 $\boldsymbol{p}$ 在该基底下的坐标．

若三个基向量两两垂直且模都为 $1$，则它们构成**标准正交基**．在标准正交基下，向量的模和夹角等几何量可以直接通过坐标计算，详见[右手直角坐标系](coordinate-system.md)．

---

## 数量积与垂直

两个非零向量 $\boldsymbol{a},\boldsymbol{b}$ 的夹角 $\theta$ 定义为将它们平移到共同起点后所得的 $0\leqslant\theta\leqslant\pi$ 的角．它们的**数量积**（也称点积）定义为

$$
\boldsymbol{a}\cdot\boldsymbol{b}
=\left\lvert\boldsymbol{a}\right\rvert
\left\lvert\boldsymbol{b}\right\rvert\cos\theta.
$$

零向量与任意向量的数量积定义为 $0$．数量积的结果是一个数量，并满足

$$
\boldsymbol{a}\cdot\boldsymbol{b}
=\boldsymbol{b}\cdot\boldsymbol{a},\qquad
\left(\lambda\boldsymbol{a}\right)\cdot\boldsymbol{b}
=\lambda\left(\boldsymbol{a}\cdot\boldsymbol{b}\right),\qquad
\boldsymbol{a}\cdot\left(\boldsymbol{b}+\boldsymbol{c}\right)
=\boldsymbol{a}\cdot\boldsymbol{b}+\boldsymbol{a}\cdot\boldsymbol{c}.
$$

特别地，

$$
\boldsymbol{a}\cdot\boldsymbol{a}
=\left\lvert\boldsymbol{a}\right\rvert^2.
$$

两个非零向量垂直当且仅当它们的数量积为 $0$：

$$
\boldsymbol{a}\perp\boldsymbol{b}
\Longleftrightarrow
\boldsymbol{a}\cdot\boldsymbol{b}=0.
$$

数量积将向量的方向关系转化为代数运算，常用于求夹角、判断垂直及计算长度．在斜坐标基下如何计算数量积，可参见[斜坐标系与 Gram 矩阵](gram-matrix.md)．
