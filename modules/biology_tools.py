import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import math
import re
from collections import Counter


def show_biology_tools():
    st.header("🧬 Biology Tools")

    tool = st.selectbox(
        "Select Tool:",
        [
            "DNA/RNA Sequence Analyzer",
            "Protein Sequence Tools",
            "Genetic Code Translator",
            "Population Genetics Calculator",
            "Enzyme Kinetics Calculator",
            "Phylogenetic Analysis",
            "Molecular Weight Calculator",
            "PCR Primer Designer",
            "Hardy-Weinberg Equilibrium"
        ]
    )

    if tool == "DNA/RNA Sequence Analyzer":
        dna_rna_analyzer()
    elif tool == "Protein Sequence Tools":
        protein_sequence_tools()
    elif tool == "Genetic Code Translator":
        genetic_code_translator()
    elif tool == "Population Genetics Calculator":
        population_genetics()
    elif tool == "Enzyme Kinetics Calculator":
        enzyme_kinetics()
    elif tool == "Phylogenetic Analysis":
        phylogenetic_analysis()
    elif tool == "Molecular Weight Calculator":
        molecular_weight_calculator()
    elif tool == "PCR Primer Designer":
        pcr_primer_designer()
    elif tool == "Hardy-Weinberg Equilibrium":
        hardy_weinberg()


def dna_rna_analyzer():
    st.subheader("DNA/RNA Sequence Analyzer")

    sequence_type = st.selectbox("Sequence Type", ["DNA", "RNA"])

    sequence = st.text_area(
        f"Enter {sequence_type} Sequence",
        value="ATGCGATCGTAGCTAGCTAG" if sequence_type == "DNA" else "AUGCGAUCGUAGCUAGCUAG",
        help="Enter nucleotide sequence (A, T/U, G, C)"
    )

    if st.button("Analyze Sequence"):
        # Clean sequence
        sequence = sequence.upper().replace(" ", "").replace("\n", "")

        # Validate sequence
        if sequence_type == "DNA":
            valid_chars = set("ATGC")
            complement_map = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
        else:
            valid_chars = set("AUGC")
            complement_map = {'A': 'U', 'U': 'A', 'G': 'C', 'C': 'G'}

        if not set(sequence).issubset(valid_chars):
            st.error(f"Invalid characters in sequence. Use only {', '.join(valid_chars)}")
            return

        # Basic statistics
        st.write("**Basic Statistics:**")
        col1, col2 = st.columns(2)

        with col1:
            st.write(f"Length: {len(sequence)} nucleotides")

            # Base composition
            composition = Counter(sequence)
            for base in valid_chars:
                count = composition.get(base, 0)
                percentage = (count / len(sequence)) * 100 if len(sequence) > 0 else 0
                st.write(f"{base}: {count} ({percentage:.1f}%)")

        with col2:
            # GC content
            if sequence_type == "DNA":
                gc_count = composition.get('G', 0) + composition.get('C', 0)
            else:
                gc_count = composition.get('G', 0) + composition.get('C', 0)

            gc_content = (gc_count / len(sequence)) * 100 if len(sequence) > 0 else 0
            st.write(f"**GC Content: {gc_content:.1f}%**")

            # Melting temperature (rough estimate)
            if sequence_type == "DNA":
                if len(sequence) < 14:
                    tm = (composition.get('A', 0) + composition.get('T', 0)) * 2 + (
                                composition.get('G', 0) + composition.get('C', 0)) * 4
                else:
                    tm = 64.9 + 41 * (gc_count - 16.4) / len(sequence)
                st.write(f"Estimated Tm: {tm:.1f}°C")

        # Complement and reverse complement
        st.write("**Sequence Transformations:**")
        complement = ''.join([complement_map[base] for base in sequence])
        reverse_complement = complement[::-1]

        st.write(f"Original: {sequence}")
        st.write(f"Complement: {complement}")
        st.write(f"Reverse Complement: {reverse_complement}")

        # Reading frames (for translation)
        if len(sequence) >= 3:
            st.write("**Reading Frames:**")
            for frame in range(3):
                rf = sequence[frame:]
                rf = rf[:len(rf) // 3 * 3]  # Make length divisible by 3
                st.write(f"Frame {frame + 1}: {rf}")

        # Composition visualization
        if len(composition) > 0:
            fig = go.Figure(data=[
                go.Bar(x=list(composition.keys()), y=list(composition.values()))
            ])
            fig.update_layout(
                title="Base Composition",
                xaxis_title="Nucleotide",
                yaxis_title="Count"
            )
            st.plotly_chart(fig, use_container_width=True)


def genetic_code_translator():
    st.subheader("Genetic Code Translator")

    # Standard genetic code
    genetic_code = {
        'TTT': 'F', 'TTC': 'F', 'TTA': 'L', 'TTG': 'L',
        'TCT': 'S', 'TCC': 'S', 'TCA': 'S', 'TCG': 'S',
        'TAT': 'Y', 'TAC': 'Y', 'TAA': '*', 'TAG': '*',
        'TGT': 'C', 'TGC': 'C', 'TGA': '*', 'TGG': 'W',
        'CTT': 'L', 'CTC': 'L', 'CTA': 'L', 'CTG': 'L',
        'CCT': 'P', 'CCC': 'P', 'CCA': 'P', 'CCG': 'P',
        'CAT': 'H', 'CAC': 'H', 'CAA': 'Q', 'CAG': 'Q',
        'CGT': 'R', 'CGC': 'R', 'CGA': 'R', 'CGG': 'R',
        'ATT': 'I', 'ATC': 'I', 'ATA': 'I', 'ATG': 'M',
        'ACT': 'T', 'ACC': 'T', 'ACA': 'T', 'ACG': 'T',
        'AAT': 'N', 'AAC': 'N', 'AAA': 'K', 'AAG': 'K',
        'AGT': 'S', 'AGC': 'S', 'AGA': 'R', 'AGG': 'R',
        'GTT': 'V', 'GTC': 'V', 'GTA': 'V', 'GTG': 'V',
        'GCT': 'A', 'GCC': 'A', 'GCA': 'A', 'GCG': 'A',
        'GAT': 'D', 'GAC': 'D', 'GAA': 'E', 'GAG': 'E',
        'GGT': 'G', 'GGC': 'G', 'GGA': 'G', 'GGG': 'G'
    }

    # RNA to DNA conversion for genetic code lookup
    rna_to_dna = {'A': 'A', 'U': 'T', 'G': 'G', 'C': 'C'}

    sequence_type = st.selectbox("Input Type", ["DNA", "RNA"])

    sequence = st.text_area(
        f"Enter {sequence_type} Sequence",
        value="ATGCGATCGTAGCTAGCTAG" if sequence_type == "DNA" else "AUGCGAUCGUAGCUAGCUAG",
        help="Enter coding sequence starting from start codon"
    )

    reading_frame = st.selectbox("Reading Frame", [1, 2, 3])

    if st.button("Translate Sequence"):
        # Clean and validate sequence
        sequence = sequence.upper().replace(" ", "").replace("\n", "")

        if sequence_type == "DNA":
            valid_chars = set("ATGC")
        else:
            valid_chars = set("AUGC")
            # Convert RNA to DNA for genetic code lookup
            sequence = ''.join([rna_to_dna.get(base, base) for base in sequence])

        if not set(sequence).issubset(set("ATGC")):
            st.error("Invalid characters in sequence")
            return

        # Adjust for reading frame
        sequence = sequence[reading_frame - 1:]

        # Translate sequence
        protein_sequence = ""
        codons = []

        for i in range(0, len(sequence) - 2, 3):
            codon = sequence[i:i + 3]
            if len(codon) == 3:
                amino_acid = genetic_code.get(codon, 'X')
                protein_sequence += amino_acid
                codons.append(codon)

                # Stop at stop codon
                if amino_acid == '*':
                    break

        st.write("**Translation Results:**")
        st.write(f"**DNA Sequence (Frame {reading_frame}):** {sequence}")
        st.write(f"**Codons:** {' '.join(codons)}")
        st.write(f"**Protein Sequence:** {protein_sequence}")
        st.write(f"**Length:** {len(protein_sequence.replace('*', ''))} amino acids")

        # Amino acid composition
        if protein_sequence:
            aa_composition = Counter(protein_sequence.replace('*', ''))

            if aa_composition:
                st.write("**Amino Acid Composition:**")
                aa_df = pd.DataFrame({
                    'Amino Acid': list(aa_composition.keys()),
                    'Count': list(aa_composition.values()),
                    'Percentage': [count / len(protein_sequence.replace('*', '')) * 100 for count in
                                   aa_composition.values()]
                })
                st.dataframe(aa_df)

                # Visualization
                fig = px.bar(aa_df, x='Amino Acid', y='Count', title="Amino Acid Composition")
                st.plotly_chart(fig, use_container_width=True)

        # Show genetic code table
        if st.checkbox("Show Genetic Code Table"):
            st.write("**Standard Genetic Code:**")
            code_data = []
            for codon, aa in genetic_code.items():
                code_data.append({'Codon': codon, 'Amino Acid': aa})

            code_df = pd.DataFrame(code_data)
            st.dataframe(code_df)


def protein_sequence_tools():
    st.subheader("Protein Sequence Analysis Tools")

    # Amino acid properties
    aa_properties = {
        'A': {'name': 'Alanine', 'mw': 89.09, 'hydrophobic': True, 'charged': False},
        'R': {'name': 'Arginine', 'mw': 174.20, 'hydrophobic': False, 'charged': True},
        'N': {'name': 'Asparagine', 'mw': 132.12, 'hydrophobic': False, 'charged': False},
        'D': {'name': 'Aspartic acid', 'mw': 133.10, 'hydrophobic': False, 'charged': True},
        'C': {'name': 'Cysteine', 'mw': 121.15, 'hydrophobic': False, 'charged': False},
        'Q': {'name': 'Glutamine', 'mw': 146.15, 'hydrophobic': False, 'charged': False},
        'E': {'name': 'Glutamic acid', 'mw': 147.13, 'hydrophobic': False, 'charged': True},
        'G': {'name': 'Glycine', 'mw': 75.07, 'hydrophobic': False, 'charged': False},
        'H': {'name': 'Histidine', 'mw': 155.16, 'hydrophobic': False, 'charged': True},
        'I': {'name': 'Isoleucine', 'mw': 131.17, 'hydrophobic': True, 'charged': False},
        'L': {'name': 'Leucine', 'mw': 131.17, 'hydrophobic': True, 'charged': False},
        'K': {'name': 'Lysine', 'mw': 146.19, 'hydrophobic': False, 'charged': True},
        'M': {'name': 'Methionine', 'mw': 149.21, 'hydrophobic': True, 'charged': False},
        'F': {'name': 'Phenylalanine', 'mw': 165.19, 'hydrophobic': True, 'charged': False},
        'P': {'name': 'Proline', 'mw': 115.13, 'hydrophobic': False, 'charged': False},
        'S': {'name': 'Serine', 'mw': 105.09, 'hydrophobic': False, 'charged': False},
        'T': {'name': 'Threonine', 'mw': 119.12, 'hydrophobic': False, 'charged': False},
        'W': {'name': 'Tryptophan', 'mw': 204.23, 'hydrophobic': True, 'charged': False},
        'Y': {'name': 'Tyrosine', 'mw': 181.19, 'hydrophobic': False, 'charged': False},
        'V': {'name': 'Valine', 'mw': 117.15, 'hydrophobic': True, 'charged': False}
    }

    protein_sequence = st.text_area(
        "Enter Protein Sequence (single letter amino acid codes)",
        value="MKFTVEREHLLKPLQQVSGPLGGRTKESKMHSKTTLDGQSYGGEISFRSMERRKKRGGKDGQ",
        help="Enter amino acid sequence using single letter codes"
    )

    if st.button("Analyze Protein"):
        # Clean sequence
        sequence = protein_sequence.upper().replace(" ", "").replace("\n", "")

        # Validate sequence
        valid_aas = set(aa_properties.keys())
        if not set(sequence).issubset(valid_aas):
            invalid_chars = set(sequence) - valid_aas
            st.error(f"Invalid amino acids: {', '.join(invalid_chars)}")
            return

        # Basic statistics
        st.write("**Basic Protein Statistics:**")

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"Length: {len(sequence)} amino acids")

            # Molecular weight
            total_mw = sum(aa_properties[aa]['mw'] for aa in sequence)
            # Subtract water molecules for peptide bonds
            total_mw -= (len(sequence) - 1) * 18.015
            st.write(f"Molecular Weight: {total_mw:.2f} Da")

            # Composition
            composition = Counter(sequence)
            st.write("**Amino Acid Composition:**")
            for aa, count in sorted(composition.items()):
                percentage = (count / len(sequence)) * 100
                st.write(f"{aa}: {count} ({percentage:.1f}%)")

        with col2:
            # Hydrophobic vs hydrophilic
            hydrophobic_count = sum(1 for aa in sequence if aa_properties[aa]['hydrophobic'])
            hydrophobic_percentage = (hydrophobic_count / len(sequence)) * 100

            st.write(f"Hydrophobic residues: {hydrophobic_count} ({hydrophobic_percentage:.1f}%)")
            st.write(f"Hydrophilic residues: {len(sequence) - hydrophobic_count} ({100 - hydrophobic_percentage:.1f}%)")

            # Charged residues
            charged_count = sum(1 for aa in sequence if aa_properties[aa]['charged'])
            charged_percentage = (charged_count / len(sequence)) * 100

            st.write(f"Charged residues: {charged_count} ({charged_percentage:.1f}%)")

            # Estimate isoelectric point (simplified)
            positive_charge = sum(1 for aa in sequence if aa in 'RHK')
            negative_charge = sum(1 for aa in sequence if aa in 'DE')
            net_charge = positive_charge - negative_charge

            st.write(f"Net charge: {net_charge}")
            st.write(f"Estimated pI: ~{7 + net_charge * 0.5:.1f}")

        # Composition visualization
        composition_df = pd.DataFrame({
            'Amino Acid': list(composition.keys()),
            'Count': list(composition.values()),
            'Percentage': [count / len(sequence) * 100 for count in composition.values()]
        })

        fig = px.bar(composition_df, x='Amino Acid', y='Count',
                     title="Amino Acid Composition")
        st.plotly_chart(fig, use_container_width=True)

        # Hydropathy plot
        if len(sequence) > 1:
            st.write("**Hydropathy Analysis:**")

            # Kyte-Doolittle hydropathy scale
            hydropathy_scale = {
                'A': 1.8, 'R': -4.5, 'N': -3.5, 'D': -3.5, 'C': 2.5,
                'Q': -3.5, 'E': -3.5, 'G': -0.4, 'H': -3.2, 'I': 4.5,
                'L': 3.8, 'K': -3.9, 'M': 1.9, 'F': 2.8, 'P': -1.6,
                'S': -0.8, 'T': -0.7, 'W': -0.9, 'Y': -1.3, 'V': 4.2
            }

            window_size = st.slider("Window size for hydropathy plot", 1, 20, 9)

            if len(sequence) >= window_size:
                hydropathy_values = []
                positions = []

                for i in range(len(sequence) - window_size + 1):
                    window = sequence[i:i + window_size]
                    avg_hydropathy = sum(hydropathy_scale[aa] for aa in window) / window_size
                    hydropathy_values.append(avg_hydropathy)
                    positions.append(i + window_size // 2)

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=positions, y=hydropathy_values, mode='lines',
                                         name='Hydropathy'))
                fig.add_hline(y=0, line_dash="dash", line_color="red")
                fig.update_layout(
                    title=f"Hydropathy Plot (Window size: {window_size})",
                    xaxis_title="Position",
                    yaxis_title="Hydropathy Index"
                )
                st.plotly_chart(fig, use_container_width=True)


def population_genetics():
    st.subheader("Population Genetics Calculator")

    calculation_type = st.selectbox("Calculation Type", [
        "Allele Frequencies",
        "Genotype Frequencies",
        "Selection Coefficient",
        "Genetic Drift Simulation",
        "Migration Effect"
    ])

    if calculation_type == "Allele Frequencies":
        st.write("**Allele Frequency Calculator**")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Population Data:**")
            aa_count = st.number_input("AA genotype count", value=400, min_value=0)
            ab_count = st.number_input("AB genotype count", value=480, min_value=0)
            bb_count = st.number_input("BB genotype count", value=120, min_value=0)

        with col2:
            total_individuals = aa_count + ab_count + bb_count
            st.write(f"**Total individuals:** {total_individuals}")

            if total_individuals > 0:
                # Calculate allele frequencies
                total_alleles = 2 * total_individuals
                a_alleles = 2 * aa_count + ab_count
                b_alleles = 2 * bb_count + ab_count

                freq_a = a_alleles / total_alleles
                freq_b = b_alleles / total_alleles

                st.write("**Allele Frequencies:**")
                st.write(f"Frequency of A: {freq_a:.4f}")
                st.write(f"Frequency of B: {freq_b:.4f}")

                st.write("**Genotype Frequencies:**")
                st.write(f"AA: {aa_count / total_individuals:.4f}")
                st.write(f"AB: {ab_count / total_individuals:.4f}")
                st.write(f"BB: {bb_count / total_individuals:.4f}")

        if st.button("Calculate") and total_individuals > 0:
            # Visualization
            genotype_data = ['AA', 'AB', 'BB']
            genotype_counts = [aa_count, ab_count, bb_count]

            fig = go.Figure(data=[
                go.Bar(x=genotype_data, y=genotype_counts)
            ])
            fig.update_layout(
                title="Genotype Distribution",
                xaxis_title="Genotype",
                yaxis_title="Count"
            )
            st.plotly_chart(fig, use_container_width=True)

            # Allele frequency pie chart
            fig2 = go.Figure(data=[
                go.Pie(labels=['A allele', 'B allele'],
                       values=[a_alleles, b_alleles])
            ])
            fig2.update_layout(title="Allele Frequency Distribution")
            st.plotly_chart(fig2, use_container_width=True)

    elif calculation_type == "Genetic Drift Simulation":
        st.write("**Genetic Drift Simulation**")

        col1, col2 = st.columns(2)

        with col1:
            population_size = st.number_input("Population size", value=100, min_value=10, max_value=1000)
            initial_freq = st.number_input("Initial allele frequency", value=0.5, min_value=0.01, max_value=0.99)
            generations = st.number_input("Number of generations", value=50, min_value=1, max_value=200)

        with col2:
            num_simulations = st.number_input("Number of simulations", value=10, min_value=1, max_value=50)

        if st.button("Run Simulation"):
            # Run multiple simulations
            simulations = []

            for sim in range(num_simulations):
                frequencies = [initial_freq]
                current_freq = initial_freq

                for gen in range(generations):
                    # Number of A alleles follows binomial distribution
                    total_alleles = 2 * population_size
                    a_alleles = np.random.binomial(total_alleles, current_freq)
                    current_freq = a_alleles / total_alleles
                    frequencies.append(current_freq)

                simulations.append(frequencies)

            # Plot simulations
            fig = go.Figure()

            for i, sim in enumerate(simulations):
                fig.add_trace(go.Scatter(
                    x=list(range(generations + 1)),
                    y=sim,
                    mode='lines',
                    name=f'Simulation {i + 1}',
                    opacity=0.7
                ))

            # Add average
            avg_frequencies = np.mean(simulations, axis=0)
            fig.add_trace(go.Scatter(
                x=list(range(generations + 1)),
                y=avg_frequencies,
                mode='lines',
                name='Average',
                line=dict(color='red', width=3)
            ))

            fig.update_layout(
                title=f"Genetic Drift Simulation (N={population_size})",
                xaxis_title="Generation",
                yaxis_title="Allele Frequency",
                yaxis=dict(range=[0, 1])
            )

            st.plotly_chart(fig, use_container_width=True)

            # Final statistics
            final_frequencies = [sim[-1] for sim in simulations]
            st.write("**Final Results:**")
            st.write(f"Mean final frequency: {np.mean(final_frequencies):.4f}")
            st.write(f"Standard deviation: {np.std(final_frequencies):.4f}")
            st.write(f"Simulations reaching fixation (freq=1): {sum(1 for f in final_frequencies if f > 0.99)}")
            st.write(f"Simulations reaching loss (freq=0): {sum(1 for f in final_frequencies if f < 0.01)}")


def enzyme_kinetics():
    st.subheader("Enzyme Kinetics Calculator")

    kinetic_model = st.selectbox("Kinetic Model", [
        "Michaelis-Menten",
        "Competitive Inhibition",
        "Non-competitive Inhibition",
        "Lineweaver-Burk Plot"
    ])

    if kinetic_model == "Michaelis-Menten":
        st.write("**Michaelis-Menten Kinetics: v = (Vmax × [S]) / (Km + [S])**")

        col1, col2 = st.columns(2)

        with col1:
            vmax = st.number_input("Vmax (μmol/min)", value=100.0, min_value=0.1)
            km = st.number_input("Km (μM)", value=50.0, min_value=0.1)

        with col2:
            calculation_type = st.selectbox("Calculate", [
                "Reaction velocity (given substrate concentration)",
                "Substrate concentration (given velocity)",
                "Plot kinetic curve"
            ])

            if "given substrate" in calculation_type:
                substrate_conc = st.number_input("Substrate concentration (μM)", value=25.0, min_value=0.0)
            elif "given velocity" in calculation_type:
                velocity = st.number_input("Reaction velocity (μmol/min)", value=50.0, min_value=0.0)

        if st.button("Calculate"):
            if "Reaction velocity" in calculation_type:
                v = (vmax * substrate_conc) / (km + substrate_conc)
                st.success(f"Reaction velocity: {v:.2f} μmol/min")

                # Show what fraction of Vmax this represents
                fraction_vmax = v / vmax
                st.write(f"This is {fraction_vmax:.1%} of Vmax")

            elif "Substrate concentration" in calculation_type:
                if velocity < vmax:
                    s = (velocity * km) / (vmax - velocity)
                    st.success(f"Substrate concentration: {s:.2f} μM")
                else:
                    st.error("Velocity cannot exceed Vmax")

            elif "Plot kinetic curve" in calculation_type:
                # Generate kinetic curve
                s_range = np.linspace(0, km * 10, 1000)
                v_range = (vmax * s_range) / (km + s_range)

                fig = go.Figure()
                fig.add_trace(go.Scatter(x=s_range, y=v_range, mode='lines',
                                         name='Michaelis-Menten'))

                # Add Km and Vmax/2 point
                v_half = vmax / 2
                fig.add_trace(go.Scatter(x=[km], y=[v_half], mode='markers',
                                         marker=dict(size=10, color='red'),
                                         name=f'Km = {km} μM'))

                # Add horizontal line at Vmax
                fig.add_hline(y=vmax, line_dash="dash", line_color="green",
                              annotation_text=f"Vmax = {vmax}")

                # Add horizontal line at Vmax/2
                fig.add_hline(y=v_half, line_dash="dash", line_color="red",
                              annotation_text=f"Vmax/2 = {v_half}")

                fig.update_layout(
                    title="Michaelis-Menten Kinetics",
                    xaxis_title="Substrate Concentration (μM)",
                    yaxis_title="Reaction Velocity (μmol/min)"
                )

                st.plotly_chart(fig, use_container_width=True)

                # Show key parameters
                st.write("**Key Parameters:**")
                st.write(f"Km = {km} μM (substrate concentration at half-maximal velocity)")
                st.write(f"Vmax = {vmax} μmol/min (maximum reaction velocity)")
                st.write(f"At [S] = Km, v = {v_half:.1f} μmol/min (50% of Vmax)")

    elif kinetic_model == "Lineweaver-Burk Plot":
        st.write("**Lineweaver-Burk Plot: 1/v = (Km/Vmax)(1/[S]) + 1/Vmax**")

        st.write("Enter experimental data:")

        # Input data
        substrate_concs = st.text_input("Substrate concentrations (μM, comma-separated)",
                                        value="10, 20, 50, 100, 200")
        velocities = st.text_input("Reaction velocities (μmol/min, comma-separated)",
                                   value="33, 50, 67, 77, 87")

        if st.button("Generate Lineweaver-Burk Plot"):
            try:
                s_values = np.array([float(x.strip()) for x in substrate_concs.split(",")])
                v_values = np.array([float(x.strip()) for x in velocities.split(",")])

                if len(s_values) != len(v_values):
                    st.error("Number of substrate concentrations must match number of velocities")
                    return

                # Calculate 1/S and 1/v
                inv_s = 1 / s_values
                inv_v = 1 / v_values

                # Linear regression
                slope, intercept = np.polyfit(inv_s, inv_v, 1)

                # Calculate Km and Vmax
                vmax_calc = 1 / intercept
                km_calc = slope * vmax_calc

                st.write("**Calculated Parameters:**")
                st.success(f"Vmax = {vmax_calc:.2f} μmol/min")
                st.success(f"Km = {km_calc:.2f} μM")

                # Plot Lineweaver-Burk
                fig = make_subplots(rows=1, cols=2,
                                    subplot_titles=("Lineweaver-Burk Plot", "Michaelis-Menten Plot"))

                # Lineweaver-Burk plot
                x_line = np.linspace(min(inv_s) * 0.8, max(inv_s) * 1.2, 100)
                y_line = slope * x_line + intercept

                fig.add_trace(go.Scatter(x=inv_s, y=inv_v, mode='markers',
                                         name='Data'), row=1, col=1)
                fig.add_trace(go.Scatter(x=x_line, y=y_line, mode='lines',
                                         name='Fit'), row=1, col=1)

                # Michaelis-Menten plot
                s_range = np.linspace(0, max(s_values) * 2, 100)
                v_range = (vmax_calc * s_range) / (km_calc + s_range)

                fig.add_trace(go.Scatter(x=s_values, y=v_values, mode='markers',
                                         name='Data'), row=1, col=2)
                fig.add_trace(go.Scatter(x=s_range, y=v_range, mode='lines',
                                         name='Fit'), row=1, col=2)

                fig.update_xaxes(title_text="1/[S] (1/μM)", row=1, col=1)
                fig.update_yaxes(title_text="1/v (min/μmol)", row=1, col=1)
                fig.update_xaxes(title_text="[S] (μM)", row=1, col=2)
                fig.update_yaxes(title_text="v (μmol/min)", row=1, col=2)

                fig.update_layout(height=400, showlegend=True)
                st.plotly_chart(fig, use_container_width=True)

                # R-squared for fit quality
                y_pred = slope * inv_s + intercept
                ss_res = np.sum((inv_v - y_pred) ** 2)
                ss_tot = np.sum((inv_v - np.mean(inv_v)) ** 2)
                r_squared = 1 - (ss_res / ss_tot)

                st.write(f"**Fit quality (R²):** {r_squared:.4f}")

            except ValueError:
                st.error("Please enter valid numeric values")


def hardy_weinberg():
    st.subheader("Hardy-Weinberg Equilibrium Calculator")

    st.write("**Hardy-Weinberg Principle for a two-allele system**")
    st.write("p² + 2pq + q² = 1 (where p + q = 1)")

    calculation_type = st.selectbox("Input Type", [
        "Allele frequencies (p and q)",
        "Genotype frequencies",
        "Phenotype data"
    ])

    if calculation_type == "Allele frequencies (p and q)":
        col1, col2 = st.columns(2)

        with col1:
            p = st.number_input("Frequency of allele A (p)", value=0.6, min_value=0.0, max_value=1.0)

        with col2:
            q = 1 - p
            st.write(f"Frequency of allele a (q): {q:.4f}")

        if st.button("Calculate Hardy-Weinberg Frequencies"):
            # Calculate expected genotype frequencies
            aa_freq = p * p
            ab_freq = 2 * p * q
            bb_freq = q * q

            st.write("**Expected Genotype Frequencies:**")
            st.success(f"AA (p²): {aa_freq:.4f}")
            st.success(f"Aa (2pq): {ab_freq:.4f}")
            st.success(f"aa (q²): {bb_freq:.4f}")

            # Verification
            total = aa_freq + ab_freq + bb_freq
            st.write(f"**Sum check:** {total:.6f} (should be 1.000)")

            # For a population of 1000 individuals
            pop_size = st.number_input("Population size for example", value=1000, min_value=1)

            st.write(f"**Expected counts in population of {pop_size}:**")
            st.write(f"AA: {aa_freq * pop_size:.0f}")
            st.write(f"Aa: {ab_freq * pop_size:.0f}")
            st.write(f"aa: {bb_freq * pop_size:.0f}")

            # Visualization
            genotypes = ['AA', 'Aa', 'aa']
            frequencies = [aa_freq, ab_freq, bb_freq]

            fig = go.Figure(data=[
                go.Bar(x=genotypes, y=frequencies)
            ])
            fig.update_layout(
                title="Hardy-Weinberg Genotype Frequencies",
                xaxis_title="Genotype",
                yaxis_title="Frequency"
            )
            st.plotly_chart(fig, use_container_width=True)

    elif calculation_type == "Genotype frequencies":
        st.write("Test if observed genotype frequencies match Hardy-Weinberg expectations")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Observed Counts:**")
            aa_observed = st.number_input("AA genotype count", value=360, min_value=0)
            ab_observed = st.number_input("Aa genotype count", value=480, min_value=0)
            bb_observed = st.number_input("aa genotype count", value=160, min_value=0)

        with col2:
            total_individuals = aa_observed + ab_observed + bb_observed
            st.write(f"**Total individuals:** {total_individuals}")

            if total_individuals > 0:
                # Calculate allele frequencies from observed data
                total_alleles = 2 * total_individuals
                a_alleles = 2 * aa_observed + ab_observed
                p_observed = a_alleles / total_alleles
                q_observed = 1 - p_observed

                st.write("**Allele frequencies from data:**")
                st.write(f"p (A): {p_observed:.4f}")
                st.write(f"q (a): {q_observed:.4f}")

        if st.button("Test Hardy-Weinberg Equilibrium") and total_individuals > 0:
            # Calculate expected frequencies
            aa_expected = p_observed * p_observed * total_individuals
            ab_expected = 2 * p_observed * q_observed * total_individuals
            bb_expected = q_observed * q_observed * total_individuals

            st.write("**Hardy-Weinberg Test Results:**")

            # Create comparison table
            comparison_data = {
                'Genotype': ['AA', 'Aa', 'aa'],
                'Observed': [aa_observed, ab_observed, bb_observed],
                'Expected': [aa_expected, ab_expected, bb_expected],
                'Difference': [aa_observed - aa_expected, ab_observed - ab_expected, bb_observed - bb_expected]
            }

            comparison_df = pd.DataFrame(comparison_data)
            st.dataframe(comparison_df)

            # Chi-square test
            chi_square = sum((obs - exp) ** 2 / exp for obs, exp in
                             zip([aa_observed, ab_observed, bb_observed],
                                 [aa_expected, ab_expected, bb_expected]))

            # Degrees of freedom = 1 for Hardy-Weinberg test
            df = 1

            st.write(f"**Chi-square statistic:** {chi_square:.4f}")
            st.write(f"**Degrees of freedom:** {df}")

            # Critical value at p = 0.05
            critical_value = 3.841  # Chi-square critical value for df=1, α=0.05

            if chi_square > critical_value:
                st.error(f"Population is NOT in Hardy-Weinberg equilibrium (χ² > {critical_value:.3f})")
            else:
                st.success(f"Population appears to be in Hardy-Weinberg equilibrium (χ² ≤ {critical_value:.3f})")

            # Visualization
            fig = go.Figure()
            x = ['AA', 'Aa', 'aa']

            fig.add_trace(go.Bar(x=x, y=[aa_observed, ab_observed, bb_observed],
                                 name='Observed', opacity=0.7))
            fig.add_trace(go.Bar(x=x, y=[aa_expected, ab_expected, bb_expected],
                                 name='Expected (H-W)', opacity=0.7))

            fig.update_layout(
                title="Observed vs Hardy-Weinberg Expected",
                xaxis_title="Genotype",
                yaxis_title="Count",
                barmode='group'
            )
            st.plotly_chart(fig, use_container_width=True)


def molecular_weight_calculator():
    st.subheader("Biological Molecular Weight Calculator")

    molecule_type = st.selectbox("Molecule Type", [
        "Protein (from amino acid sequence)",
        "DNA (from nucleotide sequence)",
        "RNA (from nucleotide sequence)"
    ])

    if molecule_type.startswith("Protein"):
        st.write("**Protein Molecular Weight Calculator**")

        # Amino acid molecular weights (average isotopic masses)
        aa_weights = {
            'A': 89.09, 'R': 174.20, 'N': 132.12, 'D': 133.10, 'C': 121.15,
            'Q': 146.15, 'E': 147.13, 'G': 75.07, 'H': 155.16, 'I': 131.17,
            'L': 131.17, 'K': 146.19, 'M': 149.21, 'F': 165.19, 'P': 115.13,
            'S': 105.09, 'T': 119.12, 'W': 204.23, 'Y': 181.19, 'V': 117.15
        }

        sequence = st.text_area("Enter protein sequence",
                                value="MKFTVEREHLLKPLQQVSGPLGGRTKESKMHSKTTLDGQSYGGEISFRSMERRKKRGGKDGQ")

        if st.button("Calculate Protein MW"):
            sequence = sequence.upper().replace(" ", "").replace("\n", "")

            if not set(sequence).issubset(set(aa_weights.keys())):
                st.error("Invalid amino acids in sequence")
                return

            # Calculate molecular weight
            total_weight = sum(aa_weights[aa] for aa in sequence)

            # Subtract water molecules for peptide bonds
            water_weight = (len(sequence) - 1) * 18.015
            final_weight = total_weight - water_weight

            st.success(f"**Molecular Weight:** {final_weight:.2f} Da")
            st.write(f"**Length:** {len(sequence)} amino acids")
            st.write(f"**Average MW per residue:** {final_weight / len(sequence):.2f} Da")

            # Additional calculations
            st.write("**Additional Information:**")
            st.write(
                f"Extinction coefficient (approx): {(sequence.count('W') * 5500 + sequence.count('Y') * 1490 + sequence.count('C') * 125):.0f} M⁻¹cm⁻¹")

    elif "DNA" in molecule_type:
        st.write("**DNA Molecular Weight Calculator**")

        # Average molecular weights for DNA nucleotides
        dna_weights = {'A': 331.2, 'T': 322.2, 'G': 347.2, 'C': 307.2}

        sequence = st.text_area("Enter DNA sequence", value="ATGCGATCGTAGCTAGCTAG")

        if st.button("Calculate DNA MW"):
            sequence = sequence.upper().replace(" ", "").replace("\n", "")

            if not set(sequence).issubset(set(dna_weights.keys())):
                st.error("Invalid nucleotides in sequence. Use A, T, G, C only.")
                return

            # Calculate molecular weight
            total_weight = sum(dna_weights[nt] for nt in sequence)

            # Subtract water for phosphodiester bonds
            water_weight = (len(sequence) - 1) * 18.015
            final_weight = total_weight - water_weight

            st.success(f"**Molecular Weight:** {final_weight:.2f} Da")
            st.write(f"**Length:** {len(sequence)} nucleotides")
            st.write(f"**GC Content:** {(sequence.count('G') + sequence.count('C')) / len(sequence) * 100:.1f}%")

    else:  # RNA
        st.write("**RNA Molecular Weight Calculator**")

        # Average molecular weights for RNA nucleotides
        rna_weights = {'A': 347.2, 'U': 324.2, 'G': 363.2, 'C': 323.2}

        sequence = st.text_area("Enter RNA sequence", value="AUGCGAUCGUAGCUAGCUAG")

        if st.button("Calculate RNA MW"):
            sequence = sequence.upper().replace(" ", "").replace("\n", "")

            if not set(sequence).issubset(set(rna_weights.keys())):
                st.error("Invalid nucleotides in sequence. Use A, U, G, C only.")
                return

            # Calculate molecular weight
            total_weight = sum(rna_weights[nt] for nt in sequence)

            # Subtract water for phosphodiester bonds
            water_weight = (len(sequence) - 1) * 18.015
            final_weight = total_weight - water_weight

            st.success(f"**Molecular Weight:** {final_weight:.2f} Da")
            st.write(f"**Length:** {len(sequence)} nucleotides")
            st.write(f"**GC Content:** {(sequence.count('G') + sequence.count('C')) / len(sequence) * 100:.1f}%")


def pcr_primer_designer():
    st.subheader("PCR Primer Design Tool")

    target_sequence = st.text_area(
        "Enter target DNA sequence",
        value="ATGAAACGCATTAGCACCACCATTACCACCACCATCACCATTACCACAGCCAGGATCCATGCGATCGTAGCTAGCTAG",
        help="Enter the DNA sequence you want to amplify"
    )

    col1, col2 = st.columns(2)

    with col1:
        primer_length = st.slider("Primer length", 15, 30, 20)
        target_tm = st.slider("Target melting temperature (°C)", 50, 70, 60)

    with col2:
        amplicon_min = st.number_input("Minimum amplicon length", value=100, min_value=50)
        amplicon_max = st.number_input("Maximum amplicon length", value=500, min_value=100)

    if st.button("Design Primers"):
        sequence = target_sequence.upper().replace(" ", "").replace("\n", "")

        if not set(sequence).issubset(set("ATGC")):
            st.error("Invalid characters in sequence. Use A, T, G, C only.")
            return

        if len(sequence) < amplicon_min:
            st.error("Target sequence is shorter than minimum amplicon length")
            return

        # Simple primer design algorithm
        def calculate_tm(primer):
            """Calculate melting temperature using nearest neighbor method (simplified)"""
            gc_content = (primer.count('G') + primer.count('C')) / len(primer)
            return 64.9 + 41 * gc_content - 675 / len(primer)

        def check_secondary_structure(primer):
            """Check for potential hairpins and dimers (simplified)"""
            # Check for runs of same nucleotide
            for nt in "ATGC":
                if nt * 4 in primer:
                    return False

            # Check GC clamp (should end with G or C)
            if primer[-1] not in "GC":
                return False

            return True

        # Find forward primers
        forward_primers = []
        for start in range(min(50, len(sequence) - primer_length)):
            primer = sequence[start:start + primer_length]
            tm = calculate_tm(primer)

            if abs(tm - target_tm) <= 5 and check_secondary_structure(primer):
                forward_primers.append({
                    'sequence': primer,
                    'start': start,
                    'tm': tm,
                    'gc_content': (primer.count('G') + primer.count('C')) / len(primer) * 100
                })

        # Find reverse primers (complement of reverse sequence)
        complement_map = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
        reverse_primers = []

        for end in range(len(sequence) - min(50, len(sequence) - primer_length), len(sequence) - primer_length + 1):
            rev_seq = sequence[end:end + primer_length]
            # Get reverse complement
            primer = ''.join([complement_map[nt] for nt in rev_seq[::-1]])
            tm = calculate_tm(primer)

            if abs(tm - target_tm) <= 5 and check_secondary_structure(primer):
                reverse_primers.append({
                    'sequence': primer,
                    'end': end + primer_length,
                    'tm': tm,
                    'gc_content': (primer.count('G') + primer.count('C')) / len(primer) * 100
                })

        if forward_primers and reverse_primers:
            # Select best primer pair
            best_forward = min(forward_primers, key=lambda x: abs(x['tm'] - target_tm))
            best_reverse = min(reverse_primers, key=lambda x: abs(x['tm'] - target_tm))

            # Calculate amplicon length
            amplicon_length = best_reverse['end'] - best_forward['start']

            st.write("**Recommended Primer Pair:**")

            st.write("**Forward Primer:**")
            st.code(best_forward['sequence'])
            st.write(f"Position: {best_forward['start'] + 1}-{best_forward['start'] + primer_length}")
            st.write(f"Tm: {best_forward['tm']:.1f}°C")
            st.write(f"GC content: {best_forward['gc_content']:.1f}%")

            st.write("**Reverse Primer:**")
            st.code(best_reverse['sequence'])
            st.write(f"Position: {best_reverse['end'] - primer_length + 1}-{best_reverse['end']}")
            st.write(f"Tm: {best_reverse['tm']:.1f}°C")
            st.write(f"GC content: {best_reverse['gc_content']:.1f}%")

            st.write(f"**Expected amplicon length:** {amplicon_length} bp")

            if amplicon_min <= amplicon_length <= amplicon_max:
                st.success("Amplicon length is within specified range")
            else:
                st.warning("Amplicon length is outside specified range")

            # Show primer locations on sequence
            if len(sequence) <= 200:  # Only show for shorter sequences
                st.write("**Primer Binding Sites:**")

                # Highlight primer binding sites
                seq_display = list(sequence)

                # Mark forward primer
                for i in range(best_forward['start'], best_forward['start'] + primer_length):
                    seq_display[i] = f"**{seq_display[i]}**"

                # Mark reverse primer binding (on reverse strand)
                for i in range(best_reverse['end'] - primer_length, best_reverse['end']):
                    seq_display[i] = f"__{seq_display[i]}__"

                st.markdown(''.join(seq_display))
                st.write("**Bold**: Forward primer binding site")
                st.write("__Underlined__: Reverse primer binding site")

        else:
            st.error("No suitable primers found with the specified criteria. Try adjusting the parameters.")


def phylogenetic_analysis():
    st.subheader("Phylogenetic Analysis Tools")

    analysis_type = st.selectbox("Analysis Type", [
        "Sequence Similarity Matrix",
        "Simple Distance Calculation",
        "Mutation Analysis"
    ])

    if analysis_type == "Sequence Similarity Matrix":
        st.write("**Calculate similarity between multiple sequences**")

        num_sequences = st.number_input("Number of sequences", value=3, min_value=2, max_value=10)

        sequences = {}
        sequence_names = []

        for i in range(num_sequences):
            col1, col2 = st.columns([1, 3])
            with col1:
                name = st.text_input(f"Sequence {i + 1} name", value=f"Seq_{i + 1}", key=f"name_{i}")
                sequence_names.append(name)
            with col2:
                seq = st.text_input(f"Sequence {i + 1}",
                                    value="ATGCGATCGTAG" + "C" * i + "CTAGCTAG",
                                    key=f"seq_{i}")
                sequences[name] = seq.upper().replace(" ", "")

        if st.button("Calculate Similarity Matrix"):
            # Validate sequences
            for name, seq in sequences.items():
                if not set(seq).issubset(set("ATGCN-")):
                    st.error(f"Invalid characters in {name}. Use A, T, G, C, N, - only.")
                    return

            # Calculate pairwise similarities
            similarity_matrix = np.zeros((num_sequences, num_sequences))

            for i, name1 in enumerate(sequence_names):
                for j, name2 in enumerate(sequence_names):
                    if i == j:
                        similarity_matrix[i][j] = 100.0
                    else:
                        seq1 = sequences[name1]
                        seq2 = sequences[name2]

                        # Align sequences to same length (simple padding)
                        max_len = max(len(seq1), len(seq2))
                        seq1 = seq1.ljust(max_len, '-')
                        seq2 = seq2.ljust(max_len, '-')

                        # Calculate similarity
                        matches = sum(1 for a, b in zip(seq1, seq2) if a == b and a != '-' and b != '-')
                        total_positions = sum(1 for a, b in zip(seq1, seq2) if a != '-' and b != '-')

                        if total_positions > 0:
                            similarity = (matches / total_positions) * 100
                        else:
                            similarity = 0

                        similarity_matrix[i][j] = similarity

            # Display similarity matrix
            st.write("**Similarity Matrix (%):**")
            similarity_df = pd.DataFrame(similarity_matrix,
                                         index=sequence_names,
                                         columns=sequence_names)
            st.dataframe(similarity_df.round(1))

            # Heatmap visualization
            fig = px.imshow(similarity_matrix,
                            x=sequence_names,
                            y=sequence_names,
                            color_continuous_scale='Viridis',
                            title="Sequence Similarity Heatmap")

            # Add text annotations
            for i in range(num_sequences):
                for j in range(num_sequences):
                    fig.add_annotation(
                        x=j, y=i,
                        text=f"{similarity_matrix[i][j]:.1f}%",
                        showarrow=False,
                        font=dict(color="white" if similarity_matrix[i][j] < 50 else "black")
                    )

            st.plotly_chart(fig, use_container_width=True)

            # Distance matrix (100 - similarity)
            st.write("**Distance Matrix (100 - similarity):**")
            distance_matrix = 100 - similarity_matrix
            distance_df = pd.DataFrame(distance_matrix,
                                       index=sequence_names,
                                       columns=sequence_names)
            st.dataframe(distance_df.round(1))

    elif analysis_type == "Simple Distance Calculation":
        st.write("**Calculate evolutionary distance between two sequences**")

        col1, col2 = st.columns(2)

        with col1:
            seq1_name = st.text_input("Sequence 1 name", value="Species A")
            seq1 = st.text_area("Sequence 1", value="ATGCGATCGTAGCTAGCTAG")

        with col2:
            seq2_name = st.text_input("Sequence 2 name", value="Species B")
            seq2 = st.text_area("Sequence 2", value="ATGCGATCGTCGCTAGCTAG")

        if st.button("Calculate Distance"):
            seq1 = seq1.upper().replace(" ", "").replace("\n", "")
            seq2 = seq2.upper().replace(" ", "").replace("\n", "")

            # Align to same length
            max_len = max(len(seq1), len(seq2))
            seq1 = seq1.ljust(max_len, '-')
            seq2 = seq2.ljust(max_len, '-')

            # Calculate different distance metrics
            total_positions = len(seq1)
            matches = sum(1 for a, b in zip(seq1, seq2) if a == b)
            mismatches = sum(1 for a, b in zip(seq1, seq2) if a != b and a != '-' and b != '-')
            gaps = sum(1 for a, b in zip(seq1, seq2) if a == '-' or b == '-')

            # Hamming distance
            hamming_distance = mismatches + gaps

            # Sequence identity
            identity = (matches / total_positions) * 100

            # p-distance (proportion of different sites)
            p_distance = mismatches / (total_positions - gaps) if (total_positions - gaps) > 0 else 0

            # Jukes-Cantor distance (simple model)
            if p_distance < 0.75:
                jc_distance = -0.75 * math.log(1 - (4 / 3) * p_distance)
            else:
                jc_distance = float('inf')

            st.write("**Distance Analysis Results:**")
            st.write(f"**Sequence length:** {total_positions} bp")
            st.write(f"**Matches:** {matches}")
            st.write(f"**Mismatches:** {mismatches}")
            st.write(f"**Gaps:** {gaps}")
            st.write(f"**Sequence identity:** {identity:.2f}%")
            st.write(f"**Hamming distance:** {hamming_distance}")
            st.write(f"**p-distance:** {p_distance:.4f}")
            if jc_distance != float('inf'):
                st.write(f"**Jukes-Cantor distance:** {jc_distance:.4f}")
            else:
                st.write("**Jukes-Cantor distance:** Cannot calculate (too divergent)")

            # Show alignment
            if len(seq1) <= 100:  # Only show for shorter sequences
                st.write("**Sequence Alignment:**")
                st.code(f"{seq1_name}: {seq1}")
                st.code(f"{seq2_name}: {seq2}")

                # Show differences
                differences = ''.join(['|' if a == b else '*' if a != '-' and b != '-' else ' '
                                       for a, b in zip(seq1, seq2)])
                st.code(f"{'Match:':<{len(seq1_name) + 2}} {differences}")
                st.write("| = match, * = mismatch, (space) = gap")
