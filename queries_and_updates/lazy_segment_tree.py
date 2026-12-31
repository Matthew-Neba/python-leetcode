
class LazySegmentTree:
    def __init__(self, arr):
        N = len(arr)
        self.N = N
        self.tree = [0] * (4 * N)
        self.lazy = [0] * (4 * N)

        self.build(1, 0, N - 1, arr)

    def build(self,t_idx, t_l, t_r, arr):
        if t_l == t_r:
            self.tree[t_idx] = arr[t_l]
            return

        mid  = (t_l + t_r) // 2

        self.build(2*t_idx, t_l, mid, arr)
        self.build(2*t_idx + 1, mid + 1, t_r, arr)

        self.tree[t_idx] = self.tree[2*t_idx] + self.tree[2 * t_idx + 1]

    # apply update to this node and set lazy
    def apply(self, t_idx, t_l, t_r, val):
        self.tree[t_idx] += val * (t_r - t_l + 1)
        self.lazy[t_idx] += val

    # push lazy updates to children and set thier lazy
    def push(self, t_idx, t_l, t_r):
        mid = (t_l + t_r) // 2

        self.apply(2 * t_idx, t_l, mid, self.lazy[t_idx])
        self.apply(2 * t_idx + 1, mid + 1, t_r,  self.lazy[t_idx])

        self.lazy[t_idx] = 0

    # two jobs here, 1)apply the current update (val) and propagateit 2) propagate the previous set lazies (done by push)
    def _update(self, t_idx, t_l, t_r, q_l, q_r, val):
        # tree fully contained in query
        if t_l >= q_l and t_r <= q_r:
            # update value for this node and propagate to children, lazy segtree stuff, do 1)
            self.apply(t_idx, t_l, t_r, val)
            return

        if q_r < t_l or q_l > t_r:
            return

        # partially contained, update child nodes, they will now also have fully correct values (atleast those we touch)
        mid = (t_l + t_r) // 2

        # do 2)
        self.push(t_idx, t_l, t_r)

        # do 1)
        self._update(2*t_idx, t_l, mid, q_l, q_r, val)
        self._update(2*t_idx + 1, mid + 1, t_r, q_l, q_r, val)

        # children have been updated, update this node, 
        self.tree[t_idx] = self.tree[2 * t_idx] + self.tree[2 * t_idx + 1]

    # two jobs here , 1) properly query, 2) propagate the previous set lazies (done by push)
    def _query(self, t_idx, t_l, t_r, q_l, q_r):
        if t_l >= q_l and t_r <= q_r:
            return self.tree[t_idx]

        if q_r < t_l or q_l > t_r:
            return 0

        mid = (t_l + t_r) // 2

        # do 2)
        self.push(t_idx, t_l, t_r)

        res = 0
        res += self._query(2 * t_idx, t_l, mid, q_l, q_r)
        res += self._query(2 * t_idx + 1, mid + 1, t_r, q_l, q_r)

        return res

    def update(self, q_l, q_r, val):
        return self._update(1, 0, self.N - 1, q_l, q_r, val)

    def query(self, q_l, q_r):
            return self._query(1, 0, self.N - 1, q_l, q_r)
    




    




