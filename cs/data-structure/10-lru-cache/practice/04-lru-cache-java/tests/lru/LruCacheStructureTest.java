package lru;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.junit.jupiter.api.Assertions.fail;

import java.lang.reflect.Field;
import java.lang.reflect.Modifier;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * 캐시의 속 — 맵의 값은 노드이고, 순서는 직접 만든 줄(DoublyLinkedList)이 든다.
 *
 * <p>java.util.LinkedHashMap 의 접근 순서(accessOrder)를 켜면 줄 없이도 겉으로는 똑같은 LRU 캐시가 된다.
 * 그러면 이 문제가 시키는 것(맵과 줄을 직접 엮기)이 사라지므로, 겉의 동작만 보는 다른 테스트로는 가를 수 없는 그것을
 * 여기서 리플렉션으로 LruCache 의 필드를 열어 본다. 보는 것은 LruCache 자신이 선언한 static 이 아닌 필드의 값뿐이다.
 */
@Timeout(value = 5, threadMode = Timeout.ThreadMode.SEPARATE_THREAD)
class LruCacheStructureTest {

    /** LruCache 자신이 선언한 static 이 아닌 필드의 값들. */
    static List<Object> fieldValues(LruCache<?, ?> cache) {
        List<Object> values = new ArrayList<>();
        for (Field field : LruCache.class.getDeclaredFields()) {
            if (Modifier.isStatic(field.getModifiers())) {
                continue;
            }
            try {
                field.setAccessible(true);
                values.add(field.get(cache));
            } catch (ReflectiveOperationException | RuntimeException problem) {
                fail("LruCache 의 필드 " + field.getName() + " 를 읽지 못했다: " + problem);
            }
        }
        return values;
    }

    /** 필드 가운데 type 의 값을 가진 것 — 정확히 하나여야 한다. */
    static <Wanted> Wanted theOnlyFieldOfType(LruCache<?, ?> cache, Class<Wanted> type, String what) {
        List<Object> found = new ArrayList<>();
        for (Object value : fieldValues(cache)) {
            if (type.isInstance(value)) {
                found.add(value);
            }
        }
        assertEquals(1, found.size(), "LruCache 의 필드 가운데 " + what + " 가 정확히 하나여야 한다 — " + found.size() + "개다");
        return type.cast(found.get(0));
    }

    /** 줄을 head 에서 tail 까지 훑은 노드들 — 칸 수에 상한을 두어 고리가 있어도 끝난다. */
    static List<ListNode<?, ?>> walk(DoublyLinkedList<?, ?> order, int limit) {
        List<ListNode<?, ?>> nodes = new ArrayList<>();
        ListNode<?, ?> current = order.head.next;
        while (current != order.tail) {
            assertNotNull(current, "줄을 훑다가 null 을 만났다 — 줄이 끊겼다");
            nodes.add(current);
            assertTrue(nodes.size() <= limit, "줄을 " + limit + "칸 넘게 훑었다 — 고리가 생겼다");
            current = current.next;
        }
        return nodes;
    }

    static List<Object> keysOf(List<ListNode<?, ?>> nodes) {
        List<Object> keys = new ArrayList<>();
        for (ListNode<?, ?> node : nodes) {
            keys.add(node.key);
        }
        return keys;
    }

    /** 축출 · get · 덮어쓰기 · remove 를 거친 캐시 — 차례는 [4, 2, 5, 3]. */
    static LruCache<Integer, String> exercised() {
        LruCache<Integer, String> cache = new LruCache<>(4);
        for (int key = 1; key <= 4; key++) {
            cache.put(key, "value-" + key);
        }
        cache.get(1); // [2, 3, 4, 1]
        cache.put(2, "again"); // [3, 4, 1, 2]
        cache.put(5, "value-5"); // 꽉 참 — 3 을 버린다 [4, 1, 2, 5]
        cache.remove(1); // [4, 2, 5]
        cache.put(3, "value-3"); // [4, 2, 5, 3]
        cache.get(2); // [4, 5, 3, 2]
        cache.get(5); // [4, 3, 2, 5]
        cache.get(3); // [4, 2, 5, 3]
        return cache;
    }

    @Test
    void noLinkedHashMapOrLinkedHashSetInTheFields() {
        LruCache<Integer, String> cache = exercised();
        for (Object value : fieldValues(cache)) {
            assertFalse(value instanceof LinkedHashMap, "LruCache 의 필드에 LinkedHashMap 이 있다 — 순서는 직접 만든 줄이 든다(HashMap 을 쓴다)");
            assertFalse(value instanceof LinkedHashSet, "LruCache 의 필드에 LinkedHashSet 이 있다 — 순서는 직접 만든 줄이 든다");
        }
    }

    @Test
    void orderIsHeldByTheDoublyLinkedList() {
        LruCache<Integer, String> cache = exercised();
        DoublyLinkedList<?, ?> order = theOnlyFieldOfType(cache, DoublyLinkedList.class, "DoublyLinkedList(줄)");
        assertEquals(List.of(4, 2, 5, 3), cache.keysInOrder(), "축출 · get · 덮어쓰기 · remove 뒤의 차례가 다르다");
        assertEquals(cache.keysInOrder(), keysOf(walk(order, cache.size() + 1)),
                "줄(DoublyLinkedList)의 키 차례가 keysInOrder 와 다르다 — 순서는 줄이 들어야 한다");
        cache.get(4); // [2, 5, 3, 4]
        cache.put(6, "value-6"); // 꽉 참 — 2 를 버린다
        assertEquals(List.of(5, 3, 4, 6), keysOf(walk(order, cache.size() + 1)), "get · 축출 뒤에 줄이 따라 바뀌지 않았다");
    }

    @Test
    void indexMapsEachKeyToItsNodeInTheList() {
        LruCache<Integer, String> cache = exercised();
        DoublyLinkedList<?, ?> order = theOnlyFieldOfType(cache, DoublyLinkedList.class, "DoublyLinkedList(줄)");
        Map<?, ?> index = theOnlyFieldOfType(cache, Map.class, "java.util.Map(키 → 노드)");
        List<ListNode<?, ?>> nodes = walk(order, cache.size() + 1);
        assertEquals(nodes.size(), index.size(), "맵의 항목 수와 줄의 노드 수가 다르다 — 맵과 줄이 어긋났다");
        for (ListNode<?, ?> node : nodes) {
            Object mapped = index.get(node.key);
            if (!(mapped instanceof ListNode)) {
                fail("맵이 키 " + node.key + " 에 " + mapped + " 를 담았다 — 맵의 값은 값이 아니라 그 키의 노드다");
            }
            assertSame(node, mapped, "맵이 키 " + node.key + " 에 줄에 있는 노드가 아닌 다른 노드를 담았다");
        }
        assertEquals("again", ((ListNode<?, ?>) index.get(2)).value, "노드가 덮어쓴 값을 들고 있지 않다");
    }
}
