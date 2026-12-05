package lru;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertSame;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.junit.jupiter.api.Assertions.fail;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.NoSuchElementException;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.Timeout;

/**
 * 줄(lru/DoublyLinkedList.java) — 꼬리표 노드 · 링크 네 줄 · 떼어낸 노드의 손 놓기.
 *
 * <p>assertSound 가 앞으로 훑은 것과 뒤로 훑은 것이 서로의 역순인지 본다.
 * prev 를 제대로 잇지 않는 줄도 앞으로만 훑으면 멀쩡해 보이기 때문이다.
 * 훑기는 칸 수에 상한을 두어 고리가 생겨도 끝난다. 테스트마다 5초의 상한도 건다.
 */
@Timeout(value = 5, threadMode = Timeout.ThreadMode.SEPARATE_THREAD)
class DoublyLinkedListTest {

    /** 줄을 앞뒤로 훑어 expectedKeys 와 같은지, 링크가 서로 맞물리는지 본다. 고리가 있으면 멈춘다. */
    static void assertSound(DoublyLinkedList<String, String> order, List<String> expectedKeys) {
        int limit = expectedKeys.size() + 1;
        List<String> forward = new ArrayList<>();
        ListNode<String, String> current = order.head.next;
        while (current != order.tail) {
            assertNotNull(current, "앞으로 훑다가 null 을 만났다 — 줄이 끊겼다(여기까지 " + forward + ")");
            assertNotNull(current.next, "키 " + current.key + " 의 next 가 null 이다 — 줄이 끊겼다");
            assertSame(current, current.next.prev, "키 " + current.key + " 의 다음 노드가 이 노드를 prev 로 가리키지 않는다");
            forward.add(current.key);
            assertTrue(forward.size() <= limit, "앞으로 " + limit + "칸 넘게 훑었다 — 고리가 생겼다(" + forward + ")");
            current = current.next;
        }
        List<String> backward = new ArrayList<>();
        current = order.tail.prev;
        while (current != order.head) {
            assertNotNull(current, "뒤로 훑다가 null 을 만났다 — prev 가 이어져 있지 않다(여기까지 " + backward + ")");
            backward.add(current.key);
            assertTrue(backward.size() <= limit, "뒤로 " + limit + "칸 넘게 훑었다 — 뒤쪽에 고리가 생겼다(" + backward + ")");
            current = current.prev;
        }
        assertEquals(expectedKeys, forward, "앞으로 훑은 차례가 다르다");
        List<String> reversed = new ArrayList<>(forward);
        Collections.reverse(reversed);
        assertEquals(reversed, backward, "뒤로 훑은 것이 앞으로 훑은 것의 역순이 아니다");
    }

    /** 이터레이터로 훑은 키 — 칸 수에 상한을 두어 고리가 있어도 끝난다. */
    static List<String> iteratedKeys(DoublyLinkedList<String, String> order, int limit) {
        List<String> keys = new ArrayList<>();
        for (ListNode<String, String> node : order) {
            keys.add(node.key);
            if (keys.size() > limit) {
                fail("이터레이터가 " + limit + "개 넘게 주었다 — 고리가 생겼거나 꼬리표를 넘어 훑는다(" + keys + ")");
            }
        }
        return keys;
    }

    /** keys 를 차례로 linkLast 한 줄과 그 노드들(키 → 노드). */
    static Map<String, ListNode<String, String>> linkAll(DoublyLinkedList<String, String> order, String... keys) {
        Map<String, ListNode<String, String>> nodes = new LinkedHashMap<>();
        for (String key : keys) {
            ListNode<String, String> node = new ListNode<>(key, "value-" + key);
            nodes.put(key, node);
            order.linkLast(node);
        }
        return nodes;
    }

    @Test
    void emptyListLinksTheTwoSentinelsToEachOther() {
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        assertNotNull(order.head, "head 꼬리표가 없다");
        assertNotNull(order.tail, "tail 꼬리표가 없다");
        assertSame(order.tail, order.head.next, "빈 줄은 head.next 가 tail 이다");
        assertSame(order.head, order.tail.prev, "빈 줄은 tail.prev 가 head 다");
        assertNull(order.head.key, "꼬리표는 키를 담지 않는다");
        assertNull(order.tail.key, "꼬리표는 키를 담지 않는다");
        assertNull(order.oldest(), "빈 줄의 oldest() 는 null 이다");
        assertEquals(List.of(), iteratedKeys(order, 0), "빈 줄을 훑으면 아무것도 안 나온다 — 꼬리표는 나오지 않는다");
    }

    @Test
    void linkLastAppendsInOrderAndKeepsBothDirections() {
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        linkAll(order, "a", "b", "c");
        assertSound(order, List.of("a", "b", "c"));
        assertEquals(List.of("a", "b", "c"), iteratedKeys(order, 3), "훑기는 오래된 것부터다");
    }

    @Test
    void singleNodeIsBothOldestAndNewest() {
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        ListNode<String, String> only = linkAll(order, "only").get("only");
        assertSame(only, order.head.next);
        assertSame(only, order.tail.prev);
        assertSame(only, order.oldest());
    }

    @Test
    void oldestIsTheFirstLinkedNode() {
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        Map<String, ListNode<String, String>> nodes = linkAll(order, "a", "b", "c");
        assertSame(nodes.get("a"), order.oldest());
    }

    @Test
    void unlinkMiddleFirstAndLast() {
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        Map<String, ListNode<String, String>> nodes = linkAll(order, "a", "b", "c", "d");
        order.unlink(nodes.get("b"));
        assertSound(order, List.of("a", "c", "d"));
        order.unlink(nodes.get("a"));
        assertSound(order, List.of("c", "d"));
        assertSame(nodes.get("c"), order.oldest(), "맨 앞을 뗐으면 그다음이 가장 오래된 것이다");
        order.unlink(nodes.get("d"));
        assertSound(order, List.of("c"));
    }

    @Test
    void unlinkingTheOnlyNodeReturnsToTheEmptyState() {
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        order.unlink(linkAll(order, "only").get("only"));
        assertSame(order.tail, order.head.next, "다 떼어내면 꼬리표 둘이 다시 서로를 가리켜야 한다");
        assertSame(order.head, order.tail.prev, "다 떼어내면 꼬리표 둘이 다시 서로를 가리켜야 한다");
        assertNull(order.oldest());
    }

    @Test
    void unlinkedNodeLetsGoOfItsNeighbours() {
        // 떼어낸 노드가 이웃을 붙들고 있으면, 그 노드 하나만 남아 있어도 줄 전체가 메모리에서 풀려나지 않는다.
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        ListNode<String, String> middle = linkAll(order, "a", "b", "c").get("b");
        order.unlink(middle);
        assertNull(middle.prev, "떼어낸 노드의 prev 가 아직 이웃을 가리킨다");
        assertNull(middle.next, "떼어낸 노드의 next 가 아직 이웃을 가리킨다");
    }

    @Test
    void unlinkThenLinkLastMovesANodeToTheBack() {
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        ListNode<String, String> first = linkAll(order, "a", "b", "c").get("a");
        order.unlink(first);
        order.linkLast(first);
        assertSound(order, List.of("b", "c", "a"));
        assertEquals("value-a", first.value, "옮겨도 노드의 값은 그대로다");
    }

    @Test
    void linkLastOntoANonEmptyListKeepsTheOldLastReachable() {
        // linkLast 가 tail.prev 를 먼저 바꾸면 원래 마지막 노드로 가는 길을 잃는다 — 뒤로 훑으면 드러난다.
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        ListNode<String, String> second = linkAll(order, "a", "b").get("b");
        order.linkLast(new ListNode<>("c", "value-c"));
        assertSound(order, List.of("a", "b", "c"));
        assertEquals("c", second.next.key);
        assertSame(second, order.tail.prev.prev);
    }

    @Test
    void iteratorStopsAtTheEndAndThenThrows() {
        // Iterator 의 약속 — hasNext 가 false 가 된 뒤의 next() 는 NoSuchElementException 이다(꼬리표나 null 을 주지 않는다).
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        linkAll(order, "a", "b");
        Iterator<ListNode<String, String>> iterator = order.iterator();
        assertTrue(iterator.hasNext());
        assertEquals("a", iterator.next().key);
        assertTrue(iterator.hasNext());
        assertEquals("b", iterator.next().key);
        assertFalse(iterator.hasNext(), "마지막 노드 뒤에서 hasNext 가 true 다 — 꼬리표를 주려 한다");
        assertThrows(NoSuchElementException.class, iterator::next, "끝을 지난 next() 는 NoSuchElementException 이다");
    }

    @Test
    void manyMovesKeepTheListSound() {
        DoublyLinkedList<String, String> order = new DoublyLinkedList<>();
        String[] keys = new String[20];
        for (int position = 0; position < keys.length; position++) {
            keys[position] = "k" + position;
        }
        Map<String, ListNode<String, String>> nodes = linkAll(order, keys);
        List<String> expected = new ArrayList<>(List.of(keys));
        for (int step = 0; step < 200; step++) {
            String key = keys[(step * 7) % keys.length];
            order.unlink(nodes.get(key));
            order.linkLast(nodes.get(key));
            expected.remove(key);
            expected.add(key);
            assertSound(order, expected);
        }
    }
}
