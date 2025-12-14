import random
import math


def genetic_compiler(genome_male, genome_female):
    genetic_length = 19  # starting at 0    ||     Static for now

    # Mutant gene to add random shifts during mutation
    genome_mutator = [

        (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255),
        )
        for i in range(genetic_length)
    ]

    product_genome = []
    _x = 0

    # for (tuple, ) in male and female and mutant do...
    for m, f, mt in zip(genome_male, genome_female, genome_mutator):
        max_value = genetic_length * 3
        _rgb_value_max = 255

        # region [0][x] Genetic stability slope normalized to values 0 to 1
        # Male
        m_stability_slope = m[0] / _rgb_value_max
        m_stability_sharpness = m[1] / _rgb_value_max
        m_stability_curve = round(m[2] / _rgb_value_max * 2)

        # Female
        f_stability_slope = f[0] / _rgb_value_max
        f_stability_sharpness = f[1] / _rgb_value_max
        f_stability_curve = round(f[2] / _rgb_value_max * 2)

        # Mutator
        mt_stability_slope = mt[0] / _rgb_value_max
        mt_stability_sharpness = mt[1] / _rgb_value_max
        mt_stability_curve = round(mt[2] / _rgb_value_max * 2)

        # endregion

        # The function of [0][_y] producing stability_weight_0

        def genome_stabilizer(_x, slope, sharpness, curve):

            # normalized x
            _t = _x / max_value      # goes 0 → 1
            _rt = 1 - _t              # reverse

            # Take slope as s and Sharpness as h
            dispatch = {
                # linear 0–1
                0: lambda s, h: max(0.0, min(1.0, h + s * _rt)),

                # exponential 0–1
                1: lambda s, h: math.exp(-s * (_t * 10)),

                # wave 0–1
                2: lambda s, h: (math.sin((_t * 10 + s) * math.pi) * 0.5 + 0.5) ** (h * 2 + 1),
            }

            stability_weight_0 = dispatch[curve](slope, sharpness)

            # return value between 0 and 1
            return (stability_weight_0)

        # region New gene weights
        _m0 = genome_stabilizer(_x, m_stability_slope,
                                m_stability_sharpness,  m_stability_curve)
        _f0 = genome_stabilizer(_x, f_stability_slope,
                                f_stability_sharpness,  f_stability_curve)
        _mt0 = genome_stabilizer(
            _x, mt_stability_slope, mt_stability_sharpness, mt_stability_curve)

        # endregion

        # Keep range between 0 and 255
        def clamp255(x):
            return max(0, min(255, int(x)))

        total_w0 = _m0 + _f0 + _mt0 or 1.0

        # weighted combinations
        _v0 = clamp255((m[0] * _m0 + f[0] * _f0 + mt[0] * _mt0) / total_w0)
        _v1 = clamp255((m[1] * _m0 + f[1] * _f0 + mt[1] * _mt0) / total_w0)
        _v2 = clamp255((m[2] * _m0 + f[2] * _f0 + mt[2] * _mt0) / total_w0)

        new_gene = (_v0, _v1, _v2)

        _x += 1

        product_genome.append(new_gene)

    return product_genome


gene_directory = {
    "body": [(125, 125, 125)],  # [16][0 to 2]
    "leg": [(125, 125, 125)],  # [17][0 to 2]
    "eye": [(255, 125, 125)],  # [18][0 to 2]

    # [19][0 to 2]
    "color": [(random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))],
}


def animal_genome_initilizer(base_genome, gene_directory):
    _genome = []

    # Add given base gene to the new gene
    for i in base_genome:
        _genome.append(i)

    for i in gene_directory.values():
        _genome.append(i[0])

    return _genome


# All waves are: (Intensity, Frequence, Offset)
base_animal_genome = [(255, 0, 0),  # slope, sharpness, curve

                      (0, 0, 0),  # genome[x][0] mutability wave
                      (0, 0, 0),
                      (0, 0, 0),

                      (0, 0, 0),  # genome[x][1] mutability wave
                      (0, 0, 0),
                      (0, 0, 0),

                      (0, 0, 0),  # genome[x][2] mutability wave
                      (0, 0, 0),
                      (0, 0, 0),

                      (0, 0, 0),  # male dominant, femaile dominant, mutation dominant

                      (0, 0, 0),  # male dominance wave

                      (0, 0, 0),  # female dominance wave

                      (0, 0, 0),  # mutation dominance wave

                      (0, 0, 0),  # mutation style dominancea

                      (0, 0, 0),  # Structural mutation (saved for later implementation)

                      ]
