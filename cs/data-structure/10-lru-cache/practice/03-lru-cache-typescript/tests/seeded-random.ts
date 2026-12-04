/**
 * 씨앗을 고정한 난수 — 테스트가 매번 같은 연산을 흘려 실패가 매번 같은 곳에서 나게 한다.
 *
 * Math.random 은 씨앗을 줄 수 없어서 mulberry32 를 쓴다(32비트 상태 하나 · 고르게 퍼진다).
 * 테스트 파일이 아니라 테스트가 가져다 쓰는 도구다 — 이름에 test 를 넣지 않는다(Node 가 테스트로 줍는다).
 */
export class SeededRandom {
  #state: number;

  constructor(seed: number) {
    this.#state = seed >>> 0;
  }

  /** [0, 1) 의 실수. */
  next(): number {
    this.#state = (this.#state + 0x6d2b79f5) >>> 0;
    let mixed = this.#state;
    mixed = Math.imul(mixed ^ (mixed >>> 15), mixed | 1);
    mixed ^= mixed + Math.imul(mixed ^ (mixed >>> 7), mixed | 61);
    return ((mixed ^ (mixed >>> 14)) >>> 0) / 4294967296;
  }

  /** [0, limit) 의 정수. */
  below(limit: number): number {
    return Math.floor(this.next() * limit);
  }

  /** choices 가운데 하나. */
  choice<Choice>(choices: readonly Choice[]): Choice {
    return choices[this.below(choices.length)]!;
  }
}
