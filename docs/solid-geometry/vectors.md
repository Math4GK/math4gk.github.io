# 空间向量基础

空间向量的基本概念、加减法、数乘与共线关系和[平面向量](../plane-geometry/vectors.md)相同．本页介绍空间向量的基本定理及数量积等内容．

## 空间向量的基本定理

!!! note "空间向量基本定理"

    若三个向量 $\boldsymbol{a},\boldsymbol{b},\boldsymbol{c}$ 不共面，则对任意空间向量 $\boldsymbol{p}$，存在唯一的实数 $x,y,z$，使得

    $$
    \boldsymbol{p}=x\boldsymbol{a}+y\boldsymbol{b}+z\boldsymbol{c}.
    $$

三个不共面的向量称为空间的一组**基底**；其中 $\boldsymbol{a},\boldsymbol{b},\boldsymbol{c}$ 称为基向量，$x,y,z$ 称为 $\boldsymbol{p}$ 在该基底下的坐标．

!!! note "标准正交基的定义"

    若三个基向量两两垂直且模都为 $1$，则它们构成**标准正交基**．

在标准正交基下，向量的模和夹角等几何量可以直接通过坐标计算，详见[右手直角坐标系](coordinate-system.md)．

---

## 数量积与垂直

!!! note "空间向量数量积的定义"

    两个非零向量 $\boldsymbol{a},\boldsymbol{b}$ 的夹角 $\theta$ 定义为将它们平移到共同起点后所得的 $0\leqslant\theta\leqslant\pi$ 的角．它们的**数量积**（也称点积）定义为

    $$
    \boldsymbol{a}\cdot\boldsymbol{b}
    =\left\lvert\boldsymbol{a}\right\rvert
    \left\lvert\boldsymbol{b}\right\rvert\cos\theta.
    $$

    零向量与任意向量的数量积定义为 $0$．

!!! note "空间向量数量积的运算律"

    数量积的结果是一个数量，并满足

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

!!! note "空间向量垂直的判定"

    两个非零向量垂直当且仅当它们的数量积为 $0$：

    $$
    \boldsymbol{a}\perp\boldsymbol{b}
    \Longleftrightarrow
    \boldsymbol{a}\cdot\boldsymbol{b}=0.
    $$

数量积将向量的方向关系转化为代数运算，常用于求夹角、判断垂直及计算长度．在斜坐标基下如何计算数量积，可参见[斜坐标系与 Gram 矩阵](gram-matrix.md)．
