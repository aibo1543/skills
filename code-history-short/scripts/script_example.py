"""Narration for the demo. Replace with your own story.

Each line: (id, English text, pause after it in seconds, 中文对照).
Keep sentences short enough to say in one breath.
"""
# Replace BOTH TITLES and the opening hook lines (h1, h2) with the user's confirmed choice from the 5 pitches.
# Opening hook rule: Chinese hooks always start with "你敢相信吗？"; English hooks always start with "Can you believe...".
# TITLES are painted on frame 0 only; LINES start speaking immediately underneath the title.
TITLES = {'zh': ('澳大利亚打仗，', '居然输给了鸟？'), 'en': ('WAR ON', 'EMUS?')}
LINES = [
    ('h1', 'Can you believe Australia once fought a war against birds, and lost?', .35, '你敢相信吗？澳大利亚曾经和鸟打过一仗，居然还输了。'),
    ('h2', 'Here is how it happened.', .55, '事情是这样的。'),
    ('b1', 'In 1932, two soldiers brought machine guns and ten thousand bullets.', .40, '1932年，两个兵带着两挺机枪和一万发子弹去打鸸鹋。'),
]
