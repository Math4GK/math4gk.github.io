# 映射

映射是数学中的基本概念，可以理解为在任意集合上定义的广义“函数”．从概念建立的顺序来看，先引入映射，再引入函数．

高中阶段通常不考察映射的概念，这里从理论体系完整性的角度介绍相关概念．

## 映射的定义

!!! note "映射的定义"

    设 $A$ 和 $B$ 是两个给定的非空[^1]集合，如果存在一个法则 $f$，使得对于每一个 $x\in A$，按法则 $f$ 存在唯一的 $y\in B$，就称 $f$ 是 $A$ 到 $B$ 的一个**映射**，记作

    $$
    f:A\to B.
    $$

    其中 $y$ 称为元素 $x$ 在映射 $f$ 下的**像**，记作 $f(x)$，即

    $$
    y=f(x),
    $$

    而 $x$ 称为元素 $y$ 在映射 $f$ 下的一个**原像**．

    集合 $A$ 称为映射 $f$ 的**定义域**，记作 $D_f$；$A$ 中所有元素的像构成的集合称为 $f$ 的**值域**，记作 $R_f$ 或 $f(A)$，值域不一定等于 $B$．

以下是一些一般意义上的映射例子．

???+ example "映射的例子"

    1. 考虑法则 $\mathrm{initial}$，对于任意英文单词，该法则给出单词的首字母．例如：

        $$
        \mathrm{initial}(\mathtt{mapping})=\mathtt{m},\qquad
        \mathrm{initial}(\mathtt{function})=\mathtt{f},\qquad
        \mathrm{initial}(\mathtt{image})=\mathtt{i}.
        $$

        该法则定义了一个从英文单词集合到字母集合的映射．

    2. 考虑 $A=\left\{1,2,3\right\}$，$B=\left\{\mathtt{a},\mathtt{b},\mathtt{c},\mathtt{d}\right\}$，定义法则 $f$ 如下：

        $$
        f(1)=\mathtt{a},\qquad f(2)=\mathtt{b},\qquad f(3)=\mathtt{c}.
        $$

        该法则的定义域为 $A$，值域为 $\left\{\mathtt{a},\mathtt{b},\mathtt{c}\right\}$，而 $B$ 中的元素 $\mathtt{d}$ 不是任何元素的像．

---

## 映射的特殊类型

### 单射

!!! note "单射的定义"

    设映射 $f:A\to B$．如果对于任意 $x_1,x_2\in A$，由

    $$
    f(x_1)=f(x_2),
    $$

    可以推出

    $$
    x_1=x_2,
    $$

    就称 $f$ 是从 $A$ 到 $B$ 的一个**单射**．

    单射也称为**一对一映射**．直观地说，不同的元素不能有相同的像，或者说每个像至多有一个原像．

???+ example "单射的例子"

    设 $A=\left\{1,2,3\right\}$，$B=\left\{\mathtt{a},\mathtt{b},\mathtt{c},\mathtt{d}\right\}$，映射 $f:A\to B$ 定义为

    $$
    f(1)=\mathtt{a},\qquad f(2)=\mathtt{b},\qquad f(3)=\mathtt{c}.
    $$

    因为三个元素的像两两不同，所以 $f$ 是单射．元素 $\mathtt{d}$ 没有原像，因此 $f$ 不是满射．

### 满射

!!! note "满射的定义"

    设映射 $f:A\to B$．如果对于任意 $y\in B$，都存在 $x\in A$ 使得

    $$
    f(x)=y,
    $$

    就称 $f$ 是从 $A$ 到 $B$ 的一个**满射**．

    满射也称为**到上映射**．其等价条件是值域等于陪域，即

    $$
    f(A)=B.
    $$

???+ example "满射的例子"

    设 $A=\left\{1,2,3\right\}$，$B=\left\{\mathtt{a},\mathtt{b}\right\}$，映射 $f:A\to B$ 定义为

    $$
    f(1)=\mathtt{a},\qquad f(2)=\mathtt{b},\qquad f(3)=\mathtt{b}.
    $$

    $B$ 中的两个元素都有原像，所以 $f$ 是满射．由于 $f(2)=f(3)$，且 $2\ne 3$，所以 $f$ 不是单射．

### 恒等映射

!!! note "恒等映射的定义"

    设 $A$ 是一个集合．映射

    $$
    \operatorname{id}_A:A\to A,
    $$

    满足对于任意 $x\in A$ 都有

    $$
    \operatorname{id}_A(x)=x,
    $$

    就称 $\operatorname{id}_A$ 为集合 $A$ 上的**恒等映射**，也记作 $I_A$．恒等映射的定义域和值域都是 $A$．

???+ example "恒等映射的例子"

    设 $A=\left\{1,2,3\right\}$．映射 $\operatorname{id}_A:A\to A$ 定义为

    $$
    \operatorname{id}_A(1)=1,\qquad
    \operatorname{id}_A(2)=2,\qquad
    \operatorname{id}_A(3)=3.
    $$

    每个元素都是自己的像，且没有任何元素发生改变．

### 双射与一一对应

!!! note "双射的定义"

    设映射 $f:A\to B$．如果 $f$ 既是单射又是满射，就称 $f$ 是从 $A$ 到 $B$ 的一个**双射**．

    双射也称为**一一对应**．对于任意 $y\in B$，都存在唯一的 $x\in A$ 使得

    $$
    f(x)=y.
    $$

    因此，一一对应建立了集合 $A$ 和集合 $B$ 的元素之间的双向唯一配对．

???+ example "双射的例子"

    设 $A=\left\{1,2,3\right\}$，$B=\left\{\mathtt{a},\mathtt{b},\mathtt{c}\right\}$，映射 $f:A\to B$ 定义为

    $$
    f(1)=\mathtt{a},\qquad f(2)=\mathtt{b},\qquad f(3)=\mathtt{c}.
    $$

    不同元素的像不同，因此 $f$ 是单射；$B$ 中的每个元素都有原像，因此 $f$ 是满射．所以 $f$ 是双射，也就是 $A$ 与 $B$ 的一个一一对应．

[^1]: 有时也可能认为从空集到任意集合（包含空集）都存在一个平凡的映射．如果将集合与命题联系在一起，这可以被认为等价于“爆炸原理”（矛盾可以推出一切）．
