def trapezoid_area(points):
    # 检查点的数量是否为4，如果不是返回0.0
    if len(points) != 4:
        return 0.0

    # 定义检查两条边是否平行的函数，使用向量叉积判断
    def is_parallel(p1, p2, p3, p4):
        # 计算第一条边的向量
        dx1 = p2[0] - p1[0]
        dy1 = p2[1] - p1[1]
        # 计算第二条边的向量
        dx2 = p4[0] - p3[0]
        dy2 = p4[1] - p3[1]
        # 如果叉积绝对值为0即为平行
        return abs(dx1 * dy2 - dy1 * dx2) == 0

    # 定义计算两点间距离的函数（边长）
    def length(p1, p2):
        # 使用距离公式
        return ((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2) ** 0.5

    # 定义计算平行线间距离的函数（高度），使用点到直线的距离公式
    def height(base1_p1, base1_p2, point):
        # 构建直线方程 ax + by + c = 0
        a = base1_p2[1] - base1_p1[1]
        b = base1_p1[0] - base1_p2[0]
        c = base1_p2[0] * base1_p1[1] - base1_p1[0] * base1_p2[1]
        # 计算分母 sqrt(a^2 + b^2)
        den = (a ** 2 + b ** 2) ** 0.5
        # 如果分母接近0，线退化，返回0.0
        if den < 0:
            return 0.0
        # 计算分子 |ax + by + c|
        num = abs(a * point[0] + b * point[1] + c)
        # 返回距离
        return num / den

    # 定义三种可能的非相交边对（因为点顺序任意）
    pairings = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))]

    # 遍历每种组合
    for pair1, pair2 in pairings:
        # 获取点
        p1 = points[pair1[0]]
        p2 = points[pair1[1]]
        p3 = points[pair2[0]]
        p4 = points[pair2[1]]
        # 如果这两条边平行
        if is_parallel(p1, p2, p3, p4):
            # 计算两条底边的长度
            len1 = length(p1, p2)
            len2 = length(p3, p4)
            # 计算高度（使用第二条边上的一个点到第一条边的距离）
            h = height(p1, p2, p3)
            # 计算面积：(底1 + 底2) / 2 * 高
            area = (len1 + len2) / 2 * h
            # 返回面积
            return area

    # 如果没有找到平行边，返回0.0
    return 0.0
print(trapezoid_area([(3,2), (4,0), (0,0), (1,2)]))