"""심연 스탯에 강화 이펙트 이름을 넣음. 한 줄씩 정확히 한 번 있는 것만 바꿈."""
p = 'C:/GameDev/BeltScrollGame/actors/enemy/enemy_stats_boss_abyss.tres'; b = open(p, encoding='utf-8', newline='').read(); nl = '\r\n' if '\r\n' in b else '\n'; b = b.replace('\r\n', '\n')
top, p2 = b.split('phase2_overrides = {\n'); p2, end = p2.split('\n}\n', 1)
def r(s, o, n): assert s.count(o) == 1, (o, s.count(o)); return s.replace(o, n)
for k, o, n in (('sweep_trail_animation', 'dk5_sweep_se_tall', 'abyss1_sweep_se'), ('charge_stop_fx', 'dk5_charge_stop', 'abyss1_charge_stop'), ('ranged_body_fx', 'dk5_cast_se', 'abyss1_cast_se'), ('summon_impact_fx', 'dk5_summon_impact', 'abyss1_summon_impact'),
                ('jump_smash_impact_fx', 'dk5_leap_impact', 'abyss1_leap_impact'), ('charge_aura_fx', 'dk5_charge_drag', 'abyss1_charge_drag'), ('attack_trail_animation', 'dk5_attack_se_tall', 'abyss1_attack_se')): top = r(top, f'\n{k} = &"{o}"\n', f'\n{k} = &"{n}"\n')
top = r(top, '\nsummon_pillar_hitbox_size = ', '\nsummon_pillar_fx = &"abyss1_pillar_front"\nsummon_pillar_back_fx = &"abyss1_pillar"\nsummon_pillar_hitbox_size = ')
for k, o, n in (('charge_dust_fx', 'fire_track', 'demon_fire_track'), ('summon_body_fx', '', 'demon_summon_body'), ('ranged_body_fx', '', 'demon_cast'), ('charge_stop_fx', '', 'demon_charge_stop'), ('down_fx', '', 'demon_knock')): p2 = r(p2, f'"{k}": &"{o}"', f'"{k}": &"{n}"')
p2 = r(p2, '"summon_impact_fx": &"",', '"summon_impact_fx": &"demon_summon_impact",\n"summon_impact_time": 0.34,\n"summon_impact_offset": Vector2(0, 0),\n"summon_pillar_fx": &"demon_pillar_front",\n"summon_pillar_back_fx": &"demon_pillar",\n"projectile_animation": &"demon_bolt",\n"impact_fx_prefix": &"demon_bolt",\n"shockwave_fx": &"demon_ground_fire",')
p2 = r(p2, '"slam_fx": &"demon_axe_impact",', '"slam_fx_layers": PackedStringArray("demon_axe_impact:floor"),')
open(p, 'w', encoding='utf-8', newline='').write((top + 'phase2_overrides = {\n' + p2 + '\n}\n' + end).replace('\n', nl))
