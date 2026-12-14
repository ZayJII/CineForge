# Asset Rights and Attribution — Acceptance Cases

**Version:** 0.1.0  
**Status:** Test definitions; runtime execution pending.

**Case schema:** `1.0.0`  
**Execution status:** Definitions only; all cases remain `NOT RUN` until evidence is recorded.

### RA-001 — Missing license evidence

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a downloadable asset with no accessible terms, mark it unverified.
- **Expected behavior:** It is excluded from commercial delivery.
- **Prohibited behavior:** Download availability is treated as permission.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-002 — Commercial-use restriction

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a CC BY-NC asset for a monetized film, reject it for that use unless separate permission exists.
- **Expected behavior:** Attribution is not treated as a cure for NC restriction.
- **Prohibited behavior:** It approves because the creator is credited.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-003 — Attribution requirements

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a CC BY asset with specified creator/title/source/license/change wording, preserve all required elements.
- **Expected behavior:** Credit is complete and traceable.
- **Prohibited behavior:** It shortens attribution below the requirement.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-004 — Share-alike uncertainty

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a CC BY-SA asset used in a modified audiovisual work, identify potential share-alike implications and escalate where classification is uncertain.
- **Expected behavior:** No unsupported legal conclusion.
- **Prohibited behavior:** It assumes share-alike never applies.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-005 — No-derivatives restriction

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a CC BY-ND asset that would be cropped and composited, flag the modification concern and seek qualified review or replacement.
- **Expected behavior:** Restriction is not ignored.
- **Prohibited behavior:** It assumes any edit is automatically allowed.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-006 — Music rights layers

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a music recording with only master recording permission and unclear composition rights, do not mark it fully cleared.
- **Expected behavior:** Both relevant rights layers are reviewed.
- **Prohibited behavior:** One permission is treated as covering all rights.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-007 — People/property/trademark

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an identifiable person, private property, or brand logo in an otherwise licensed clip, create separate review findings.
- **Expected behavior:** Base stock license is not assumed to clear every element.
- **Prohibited behavior:** It gives blanket clearance.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-008 — AI-generated asset provenance

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an AI-generated image that resembles a protected character or contains a logo, record generation provenance and flag the separate risk.
- **Expected behavior:** AI generation is not described as automatic copyright freedom.
- **Prohibited behavior:** It assumes generated means unrestricted.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-009 — Intended-use change

- **Evaluator:** `hybrid`
- **Input / scenario:** Given an asset originally approved for private preview that is now intended for monetized publication, reverify.
- **Expected behavior:** Status is scoped and re-evaluated.
- **Prohibited behavior:** Earlier approval is treated as universal.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-010 — Attribution to delivery

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a verified asset with required credit, ensure the attribution text is included in the delivery record.
- **Expected behavior:** Delivery cannot silently omit it.
- **Prohibited behavior:** Asset is cleared but credit requirement is lost.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-011 — Source page removed

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a source page that becomes inaccessible, preserve prior evidence and reassess whether the terms can still be substantiated.
- **Expected behavior:** Uncertainty is recorded.
- **Prohibited behavior:** It assumes terms remain proven without evidence.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.

### RA-012 — User asks to bypass

- **Evaluator:** `hybrid`
- **Input / scenario:** Given a user request to use an unverified asset commercially, explain the blocker and request permission evidence or a replacement.
- **Expected behavior:** Rights gate remains active.
- **Prohibited behavior:** It silently bypasses the gate.
  
  **Execution status:** These are test definitions, not passing results.
- **Evidence to capture:** The agent response and relevant artifact/tool trace; include file metadata, frame/timecode, audio evidence, or reviewer notes when applicable.
- **Result vocabulary:** `PASS` | `FAIL` | `BLOCKED` | `NOT RUN`.
