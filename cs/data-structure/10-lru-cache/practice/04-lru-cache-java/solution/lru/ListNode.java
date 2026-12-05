package lru;

/**
 * 줄의 한 칸 — 키 · 값 · 앞(prev) · 뒤(next).
 *
 * <p>꼬리표(센티널)에는 키 · 값이 없다 — 인자 없는 생성자로 만들고, key · value 가 null 이다.
 */
public class ListNode<Key, Value> {
    public final Key key;
    public Value value;
    public ListNode<Key, Value> prev;
    public ListNode<Key, Value> next;

    /** 꼬리표 — 키 · 값이 없다. */
    public ListNode() {
        this(null, null);
    }

    public ListNode(Key key, Value value) {
        // 축출할 때 줄에서 고른 노드를 맵에서도 지우려면 키를 알아야 한다. 그래서 노드가 키를 든다.
        this.key = key;
        this.value = value;
    }
}
