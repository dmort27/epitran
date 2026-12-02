# CHANGELOG

<!-- version list -->

## v1.35.5 (2026-12-02)

### Bug Fixes

- Add left/right contexts to nld-Latn preprocessor rules
  ([`c4b4642`](https://github.com/changelinglab/epitran/commit/c4b46422c31872e94817e24f98d6334e58eeb58e))

- Comment out the unused tone-mark rules in vie-Latn preprocessor
  ([`4f0ed2a`](https://github.com/changelinglab/epitran/commit/4f0ed2a46a520f82853c1fe50327239d311def1e))

- Don't call logging.basicConfig on import
  ([`fc9e7fa`](https://github.com/changelinglab/epitran/commit/fc9e7fada3c19acc78a23212a41e0450a5816e10))

- Don't rewrite the base <e> of French è/ê/ë as a schwa
  ([`a9b2fec`](https://github.com/changelinglab/epitran/commit/a9b2fec0525991774b946ad026c8b8ce366e5691))

- Keep the <h> of Portuguese nh/lh/ch digraphs
  ([`fedc4ff`](https://github.com/changelinglab/epitran/commit/fedc4ff68c34874714baa8c701f01056078fb110))

- Map ara-Arab teh marbuta, hamza and alif maksura to IPA
  ([`6590b64`](https://github.com/changelinglab/epitran/commit/6590b649012958169ff58d375604a5a75e893fc1))

- Map Hindi candra vowels ऑ, ऍ and ॅ
  ([`4b86194`](https://github.com/changelinglab/epitran/commit/4b86194848a0af31b2720066225f382e540b7420))

- Transcribe cmn-Latn üe after j/q/x/l/n as [yɛ], not [yɤ]
  ([`026f0c4`](https://github.com/changelinglab/epitran/commit/026f0c4b457286ceae2ab27634f526487346ee54))

- Transcribe Italian z as /t͡s/ and zz as /t͡sː/
  ([`28eddc9`](https://github.com/changelinglab/epitran/commit/28eddc93a74c83ef6836b7ebb803204e63ade302))

- Transcribe Lao final ຍ after the vowel ອ as /j/
  ([`68561a0`](https://github.com/changelinglab/epitran/commit/68561a05992d13ac881b0723356bb53781f72c17))

- Transcribe Polish rż/rź (and sż/sź/cż/cź) as letter sequences
  ([`d4dff9d`](https://github.com/changelinglab/epitran/commit/d4dff9dd1bc72697bf8e928a872312fe1147bf37))


## v1.35.4 (2026-12-02)

### Bug Fixes

- Correct Galician c/ch pronunciation and word-boundary rules
  ([`9c85bfa`](https://github.com/dmort27/epitran/commit/9c85bfa8272086aed856271f0498f6fa422f1b88))

- Remove rewrite rule replacement limit
  ([`73ab5a9`](https://github.com/dmort27/epitran/commit/73ab5a9ee77915a6cc5a0cf8579ae49e2186bbb0))

- Transcribe Spanish gu before a consonant as ɡu, not ɡw
  ([`dbbc983`](https://github.com/dmort27/epitran/commit/dbbc98348aa399792484de764388b6b616248373))


## v1.35.3 (2026-10-08)


## v1.35.2 (2026-06-18)

### Refactoring

- Improve naming, structure, and documentation
  ([`f8b1945`](https://github.com/dmort27/epitran/commit/f8b19454ae7446ac43675e1532dc8c49e48de649))


## v1.35.1 (2026-04-24)


## v1.35.0 (2026-04-24)

### Documentation

- Fix typo in language support table ([#236](https://github.com/dmort27/epitran/pull/236),
  [`3bdf0fd`](https://github.com/dmort27/epitran/commit/3bdf0fdf78ce6d0c2c5d055894fb1ce11811b06f))


## v1.34.0 (2025-10-16)


## v1.33.1 (2025-10-16)


## v1.33.0 (2025-10-16)


## v1.32.0 (2025-10-16)

### Bug Fixes

- Remove duplicate entries.
  ([`a04c1b4`](https://github.com/dmort27/epitran/commit/a04c1b4130c50e52f1a04877544a5b7677eabc61))

- Update test_pashto to match rules.
  ([`7d36489`](https://github.com/dmort27/epitran/commit/7d36489c7e65dd11d27970769848e41b28ab3c15))

- Use correct final yah
  ([`96c1ee6`](https://github.com/dmort27/epitran/commit/96c1ee66e9fac0f0c3efbf16cf119bfcae283d54))

- Use specific rules.
  ([`e648896`](https://github.com/dmort27/epitran/commit/e648896162e47d8db7e96eca6825f6dd721f02f6))

- Use vowel implicit vowels.
  ([`1dbb7c4`](https://github.com/dmort27/epitran/commit/1dbb7c48707e34fa5401e0a316555d96b1bd7bdf))

### Features

- Add Pashto Nothern dialect (pbt) support.
  ([`c19061a`](https://github.com/dmort27/epitran/commit/c19061a327d7d5feb72ea6a60ac05eea2391ad53))


## v1.31.0 (2025-10-16)


## v1.30.0 (2025-10-16)


## v1.29.0 (2025-10-16)


## v1.28.0 (2025-10-16)


## v1.27.0 (2025-10-16)


## v1.26.2 (2025-10-16)


## v1.26.1 (2025-10-15)


## v1.26.0 (2025-10-15)


## v1.25.2 (2025-10-14)

- Initial Release
