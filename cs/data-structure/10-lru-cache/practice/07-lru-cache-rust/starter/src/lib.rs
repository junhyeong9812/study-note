//! LRU 캐시 — 맵(어디 있나)과 줄(언제 썼나)을 겹쳐 엮는다.

mod cache;
mod list;
mod problems;

pub use cache::Cache;
pub use list::{SlotId, SlotList};
pub use problems::{deduplicate_stream, hit_ratio};
