# 平面向量

## 向量的概念

既有大小又有方向的量称为**向量**，也称为**矢量**；只有大小、没有方向的量称为**数量**．线段 $AB$ 的长度记为 $\left\lvert AB\right\rvert$，以 $A$ 为起点、$B$ 为终点的有向线段所表示的向量记为 $\overrightarrow{AB}$，其长度称为向量的模，记为 $\left\lvert\overrightarrow{AB}\right\rvert$．

向量可以平移而不改变其大小和方向，因此通常把大小和方向都相同的有向线段看作同一个向量．例如，若 $\overrightarrow{AB}$ 与 $\overrightarrow{CD}$ 的大小和方向都相同，则

$$
\overrightarrow{AB}=\overrightarrow{CD}.
$$

虽然起点不同，$\overrightarrow{AB}$ 与 $\overrightarrow{CD}$ 的大小和方向相同，表示同一个向量：

```asy align="center"
size(8cm);
pair A = (0, 0), B = (1.5, 0.65), C = (2.4, 0.1), D = C + (B - A);
draw(A--B, blue+1bp, Arrow(2mm));
draw(C--D, blue+1bp, Arrow(2mm));
dot(A); dot(B); dot(C); dot(D);
```

图中两支蓝色箭头的起点不同，但长度和方向相同，因此表示同一个向量．

模为 $0$ 的向量称为**零向量**，记为 $\boldsymbol{0}$；模为 $1$ 的向量称为**单位向量**．方向相反且模相等的两个向量互为**相反向量**，$\boldsymbol{a}$ 的相反向量记为 $-\boldsymbol{a}$．零向量的方向不确定．

对于平面中的点 $O,A$，向量 $\overrightarrow{OA}$ 称为点 $A$ 相对于原点 $O$ 的**位置向量**．固定原点后，平面中的每个点都对应唯一的位置向量，反之亦然．

---

## 向量的加法与减法

向量加法可以用**三角形法则**或**平行四边形法则**定义．对于任意平面向量 $\boldsymbol{a},\boldsymbol{b}$，将 $\boldsymbol{b}$ 平移到 $\boldsymbol{a}$ 的终点处，则从 $\boldsymbol{a}$ 的起点指向平移后 $\boldsymbol{b}$ 的终点的向量就是 $\boldsymbol{a}+\boldsymbol{b}$．

三角形法则将两个向量首尾相接，和向量从第一个向量的起点指向第二个向量的终点：

```asy align="center"
size(7cm);
pair O = (0, 0), A = (2, 0), B = (2.8, 1.3);
draw(O--A, blue+1bp, Arrow(2mm));
draw(A--B, red+1bp, Arrow(2mm));
draw(O--B, darkgreen+1bp, Arrow(2mm));
dot(O); dot(A); dot(B);
```

图中蓝色箭头表示第一个向量，红色箭头表示首尾相接的第二个向量；深绿色箭头从第一个向量的起点指向第二个向量的终点，表示它们的和．

平行四边形法则则将两个向量平移到共同起点，平行四边形的对角线表示它们的和：

```asy align="center"
size(7cm);
pair O = (0, 0), A = (2, 0), B = (0.7, 1.3), C = A + B;
draw(O--A, blue+1bp, Arrow(2mm));
draw(O--B, red+1bp, Arrow(2mm));
draw(A--C, dashed+gray);
draw(B--C, dashed+gray);
draw(O--C, darkgreen+1bp, Arrow(2mm));
dot(O); dot(A); dot(B); dot(C);
```

图中蓝色和红色箭头表示共同起点处的两个向量，灰色虚线补出平行四边形，深绿色对角线箭头表示这两个向量的和．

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

若 $A,B,C$ 是平面中的点，则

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

空间向量也遵循这些定义与运算，相关内容见[空间向量基础](../solid-geometry/vectors.md)．
