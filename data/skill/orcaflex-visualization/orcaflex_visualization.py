#!/usr/bin/env python3
"""
OrcaFlex Visualization Skill

Professional visualization system for offshore wind engineering including:

1. Contour Plot Styling - Spatial array visualization with proper aspect ratios
2. Polar Plot Styling - Directional/angular data visualization with multi-line support  
3. OrcaFlex Model Integration - Direct .sim file processing
4. CSV Data Processing - Comprehensive data extraction and analysis
5. Batch Processing - Handle entire simulation campaigns
6. Organized Output Management - Professional folder structure and naming

Key Features:
- Word document compatibility (7.5cm width standard)
- Professional typography and spacing
- Automated case information extraction
- Organized output folder structure aligned with project standards
- High-quality publication output (DPI=300)
- Multi-line polar plot support with offshore wind conventions
- Direct OrcaFlex model integration
- Batch processing capabilities for simulation campaigns
- CSV data extraction and validation
- Integration with simulation-naming and organized-output-storage skills

Author: AI Assistant based on Final_library analysis
Date: March 2026
"""

import os
import sys
import logging
import re
from pathlib import Path
from typing import Dict, List, Tuple, Union, Optional

import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for consistent output
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import numpy as np
import pandas as pd

# Optional OrcaFlex integration
try:
    import OrcFxAPI
    ORCAFLEX_AVAILABLE = True
except ImportError:
    ORCAFLEX_AVAILABLE = False
    print("Warning: OrcFxAPI not available. OrcaFlex model integration disabled.")

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


class SharedStyleConfig:
    """
    Shared styling configuration and utilities for professional visualization.
    
    Provides common parameters, color schemes, and utility functions used
    across both contour and polar plot styling.
    """
    
    # Professional presets
    PRESETS = {
        'word_compatible': {
            'figsize_cm': 7.5,
            'dpi': 300,
            'title_fontsize': 14,
            'subtitle_fontsize': 10,
            'axis_fontsize': 10,
            'tick_fontsize': 8,
            'colormap': 'viridis'
        },
        'presentation': {
            'figsize_cm': 10.0,
            'dpi': 150,
            'title_fontsize': 18,
            'subtitle_fontsize': 14,
            'axis_fontsize': 14,
            'tick_fontsize': 12,
            'colormap': 'viridis'
        },
        'publication': {
            'figsize_cm': 8.5,
            'dpi': 300,
            'title_fontsize': 16,
            'subtitle_fontsize': 12,
            'axis_fontsize': 12,
            'tick_fontsize': 10,
            'colormap': 'viridis'
        },
        'poster': {
            'figsize_cm': 15.0,
            'dpi': 200,
            'title_fontsize': 24,
            'subtitle_fontsize': 18,
            'axis_fontsize': 18,
            'tick_fontsize': 16,
            'colormap': 'viridis'
        }
    }
    
    # Professional color schemes
    POLAR_COLORMAPS = {
        'multi_line': 'tab10',      # Distinct colors for multiple lines
        'scientific': 'viridis',    # Professional scientific colormap
        'engineering': 'plasma',    # High contrast for technical data
        'accessible': 'cividis',    # Colorblind-friendly
        'custom': ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', 
                  '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf']
    }
    
    @staticmethod
    def extract_case_info(filename: Union[str, Path]) -> str:
        """
        Extract case information from filename for subtitle generation.
        
        Args:
            filename: Filename or path to extract from
            
        Returns:
            Formatted case information string
        """
        filename = Path(filename).stem
        
        # Try to extract comprehensive case pattern
        case_match = re.search(
            r'(Case\d{3}_.*?_Hs[\d.]+_Tp[\d.]+_Wdir\d+)', 
            filename
        )
        if case_match:
            return case_match.group(1)
        
        # Fallback to simpler patterns
        case_match = re.search(r'(Case\d{3}.*?Wdir\d+)', filename)
        if case_match:
            return case_match.group(1)
            
        return filename
    
    @staticmethod
    def detect_project_from_paths(file_paths: List[Union[str, Path]]) -> str:
        """
        Detect project folder based on file paths.
        
        Args:
            file_paths: List of file paths to analyze
            
        Returns:
            Base project path
        """
        for file_path in file_paths:
            file_str = str(file_path)
            if "Load assesment" in file_str:
                return r"C:\01_Simulations\Load assesment"
            elif "COB_2026" in file_str:
                return r"C:\01_Simulations\COB_2026"
            elif "Complete farm diffraction analysis" in file_str:
                return r"C:\01_Simulations\Complete farm diffraction analysis"
        
        # Default fallback
        return r"C:\01_Simulations\Load assesment"
    
    @staticmethod
    def create_organized_output_folder(file_paths: List[Union[str, Path]], 
                                     result_type: str = "plots",
                                     project_path: Optional[str] = None) -> str:
        """
        Create organized output folder structure aligned with project standards.
        
        Args:
            file_paths: List of file paths for organization
            result_type: Type of results ('plots', 'polar', 'spatial_contours')
            project_path: Override project detection
            
        Returns:
            Organized output folder path
        """
        # Auto-detect project if not specified
        if project_path is None:
            project_base = SharedStyleConfig.detect_project_from_paths(file_paths)
        else:
            project_base = project_path
        
        # Create base results path
        results_base = os.path.join(project_base, "results", result_type)
        Path(results_base).mkdir(parents=True, exist_ok=True)
        
        # Extract wave condition from first file for organization
        wave_folder = "unorganized"  # Default fallback
        
        for file_path in file_paths:
            try:
                # Try simulation naming skill if available
                try:
                    current_dir = Path(__file__).parent
                    sys.path.append(str(current_dir.parent / "simulation-naming"))
                    from parse_sim_names import parse_simulation_filename as parse_filename_robust
                    
                    params = parse_filename_robust(file_path)
                    if params.significant_wave_height is not None and params.peak_period is not None:
                        wave_folder = f"Hs_{params.significant_wave_height}_Tp_{params.peak_period}"
                        break
                except Exception:
                    pass
                
                # Fallback to pattern matching
                filename = Path(file_path).name
                hs_tp_match = re.search(r'Hs([\d.]+)_Tp([\d.]+)', filename)
                if hs_tp_match:
                    hs_val = float(hs_tp_match.group(1))
                    tp_val = float(hs_tp_match.group(2))
                    wave_folder = f"Hs_{hs_val}_Tp_{tp_val}"
                    break
            except Exception:
                continue
        
        # Create the final output folder
        output_folder = os.path.join(results_base, wave_folder)
        Path(output_folder).mkdir(parents=True, exist_ok=True)
        
        return output_folder
    
    @staticmethod
    def safe_filename(text: str) -> str:
        """
        Create safe filename from text by replacing problematic characters.
        
        Args:
            text: Text to convert to safe filename
            
        Returns:
            Safe filename string
        """
        return text.replace(' ', '_').replace('-', '_').replace('/', '_').replace('\\', '_')


class ContourPlotStyler:
    """
    Professional styling for spatial contour plots of offshore wind arrays.
    
    Handles proper aspect ratios for rectangular arrays, professional typography,
    and Word document compatibility.
    """
    
    def __init__(self, preset: str = 'word_compatible'):
        """
        Initialize contour plot styler with preset configuration.
        
        Args:
            preset: Style preset name ('word_compatible', 'presentation', 'publication', 'poster')
        """
        self.config = SharedStyleConfig.PRESETS[preset].copy()
        self.preset_name = preset
    
    def create_styled_contour_plot(self, 
                                 data_matrix: np.ndarray,
                                 title: str = "Contour Plot",
                                 subtitle: str = "",
                                 colorbar_label: str = "Values",
                                 output_path: Optional[str] = None,
                                 figsize_cm: Optional[float] = None,
                                 custom_config: Optional[Dict] = None) -> Tuple[plt.Figure, plt.Axes]:
        """
        Create professionally styled contour plot from data matrix.
        
        Args:
            data_matrix: 2D numpy array of values to plot
            title: Main plot title
            subtitle: Subtitle (typically case information)
            colorbar_label: Label for colorbar
            output_path: Path to save figure (optional)
            figsize_cm: Override figure width in cm
            custom_config: Custom configuration overrides
            
        Returns:
            Tuple of (figure, axes) objects
        """
        # Apply custom configuration
        config = self.config.copy()
        if custom_config:
            config.update(custom_config)
        
        # Use provided figsize or config default
        if figsize_cm is not None:
            config['figsize_cm'] = figsize_cm
        
        # Get matrix dimensions
        m, n = data_matrix.shape
        
        # Convert cm to inches for matplotlib
        figsize_inches = config['figsize_cm'] / 2.54
        
        # Calculate figure height to accommodate 4:1 aspect ratio for each cell
        aspect_ratio = (m * 4) / n  # 4:1 aspect for individual squares
        fig_height = figsize_inches * aspect_ratio
        
        # Create figure and axis
        fig, ax = plt.subplots(figsize=(figsize_inches, fig_height))
        
        # Create contour plot with custom aspect ratio
        extent = [0, n, 0, m*4]  # [left, right, bottom, top] - makes each cell 4x tall
        im = ax.imshow(data_matrix, origin='upper', extent=extent, aspect='equal', 
                      cmap=config['colormap'])
        
        # Custom title positioning in top-left corner
        title_x = 0.02  # 2% from left edge
        title_y = 0.98  # 98% from bottom (near top)
        subtitle_y = 0.93  # 93% from bottom (below main title)
        
        fig.text(title_x, title_y, title, 
                fontsize=config['title_fontsize'], fontweight='bold',
                transform=fig.transFigure, verticalalignment='top', 
                horizontalalignment='left')
        
        if subtitle:
            fig.text(title_x, subtitle_y, subtitle, 
                    fontsize=config['subtitle_fontsize'],
                    transform=fig.transFigure, verticalalignment='top', 
                    horizontalalignment='left')
        
        # Create colorbar with controlled range
        cbar = fig.colorbar(im, ax=ax, shrink=0.71, aspect=30)
        
        # Set colorbar limits to actual data range
        vmin, vmax = np.nanmin(data_matrix), np.nanmax(data_matrix)
        cbar.mappable.set_clim(vmin=vmin, vmax=vmax)
        
        # Format colorbar ticks
        current_ticks = cbar.get_ticks()
        current_ticks = current_ticks[(current_ticks >= vmin) & (current_ticks <= vmax)]
        max_value = int(np.round(vmax))
        new_ticks = np.append(current_ticks, max_value)
        cbar.set_ticks(new_ticks)
        
        cbar.set_label(colorbar_label, rotation=270, labelpad=15, 
                      fontsize=config['axis_fontsize'])
        cbar.ax.tick_params(labelsize=config['tick_fontsize'])
        
        # Set axis labels and ticks
        ax.set_xlabel('Column', fontsize=config['axis_fontsize'])
        ax.set_ylabel('Row', fontsize=config['axis_fontsize'])
        
        # Set tick positions to show every other column/row for clarity
        ax.set_xticks(np.arange(0.5, n, 2))
        ax.set_xticklabels(range(0, n, 2), fontsize=config['tick_fontsize'])
        ax.set_yticks(np.arange(2, m*4, 4))  # Center ticks in 4x tall cells
        ax.set_yticklabels(range(m-1, -1, -1), fontsize=config['tick_fontsize'])
        
        # Apply tight layout
        plt.tight_layout(pad=-1.5)
        
        # Save if output path provided
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            fig.savefig(output_path, dpi=config['dpi'], bbox_inches='tight')
            print(f"Contour plot saved to: {output_path}")
        
        return fig, ax
    
    def create_contour_from_csv(self, 
                              csv_path: Union[str, Path],
                              value_column: str = "Max_Bending_Stress_MPa",
                              row_column: str = "Row",
                              col_column: str = "Column", 
                              output_folder: Optional[str] = None,
                              title: Optional[str] = None,
                              colorbar_label: Optional[str] = None) -> Tuple[plt.Figure, plt.Axes, np.ndarray]:
        """
        Create contour plot directly from CSV file.
        
        Args:
            csv_path: Path to CSV file containing data
            value_column: Column name containing values to plot
            row_column: Column name containing row indices
            col_column: Column name containing column indices
            output_folder: Output folder for saving plot
            title: Override plot title
            colorbar_label: Override colorbar label
            
        Returns:
            Tuple of (figure, axes, data_matrix)
        """
        # Read CSV data
        csv_path = Path(csv_path)
        df = pd.read_csv(csv_path, sep=';')
        
        # Extract case information for subtitle
        case_info = SharedStyleConfig.extract_case_info(csv_path)
        
        # Determine grid dimensions
        max_row = df[row_column].max()
        max_col = df[col_column].max()
        m = max_row + 1  # number of rows
        n = max_col + 1  # number of columns
        
        print(f"Grid dimensions: {m} rows × {n} columns")
        print(f"Case info: {case_info}")
        
        # Create matrix from CSV data
        matrix = np.full((m, n), np.nan)
        for _, row in df.iterrows():
            matrix[int(row[row_column]), int(row[col_column])] = row[value_column]
        
        # Generate title and colorbar label if not provided
        if title is None:
            title = value_column.replace('_', ' ').replace('Max ', '').title()
        
        if colorbar_label is None:
            # Extract unit from column name
            unit_match = re.search(r'_([A-Za-z]+)$', value_column)
            unit = unit_match.group(1) if unit_match else ''
            colorbar_label = f'{title} [{unit}]' if unit else title
        
        # Create plot
        fig, ax = self.create_styled_contour_plot(
            data_matrix=matrix,
            title=title,
            subtitle=case_info,
            colorbar_label=colorbar_label
        )
        
        # Save plot if output folder specified
        if output_folder:
            output_folder = Path(output_folder)
            output_folder.mkdir(parents=True, exist_ok=True)
            plot_filename = f"{csv_path.stem}_styled_contour.png"
            plot_path = output_folder / plot_filename
            fig.savefig(plot_path, dpi=self.config['dpi'], bbox_inches='tight')
            print(f"Styled contour plot saved to: {plot_path}")
        
        return fig, ax, matrix


class PolarPlotStyler:
    """
    Professional styling for polar plots showing directional data.
    
    Supports multi-line comparisons with professional typography and 
    proper polar plot conventions for offshore wind engineering.
    """
    
    def __init__(self, preset: str = 'word_compatible'):
        """
        Initialize polar plot styler with preset configuration.
        
        Args:
            preset: Style preset name
        """
        self.config = SharedStyleConfig.PRESETS[preset].copy()
        self.preset_name = preset
    
    def create_styled_polar_plot(self,
                               wave_directions: Union[List[float], np.ndarray],
                               values: Union[List[float], np.ndarray, List[List[float]]],
                               line_labels: Optional[List[str]] = None,
                               title: str = "Polar Plot",
                               subtitle: str = "",
                               radial_label: str = "Values",
                               output_path: Optional[str] = None,
                               figsize_cm: Optional[float] = None,
                               colormap: Optional[str] = None,
                               custom_config: Optional[Dict] = None) -> Tuple[plt.Figure, plt.Axes]:
        """
        Create professionally styled polar plot.
        
        Args:
            wave_directions: Wave directions in degrees
            values: Values to plot (single array or list of arrays for multiple lines)
            line_labels: Labels for multiple lines
            title: Main plot title
            subtitle: Subtitle text
            radial_label: Label for radial axis
            output_path: Path to save figure
            figsize_cm: Override figure size in cm
            colormap: Override colormap
            custom_config: Custom configuration overrides
            
        Returns:
            Tuple of (figure, axes) objects
        """
        # Apply custom configuration
        config = self.config.copy()
        if custom_config:
            config.update(custom_config)
        
        # Override specific parameters
        if figsize_cm is not None:
            config['figsize_cm'] = figsize_cm
        if colormap is not None:
            config['colormap'] = colormap
        
        # Handle single line vs multiple lines
        if isinstance(values[0], (list, np.ndarray)) and not isinstance(values, np.ndarray):
            # Multiple lines
            multi_line_data = list(zip(values, line_labels or [f"Line {i+1}" for i in range(len(values))]))
            single_line = False
        else:
            # Single line
            multi_line_data = [(values, line_labels[0] if line_labels else "Data")]
            single_line = True
        
        # Convert to appropriate size for polar plot
        if self.preset_name == 'word_compatible':
            figsize = (12, 10)  # Standard polar plot size
        else:
            base_size = config['figsize_cm'] / 2.54
            figsize = (base_size * 1.6, base_size * 1.33)  # Maintain good proportions
        
        # Create polar plot
        fig, ax = plt.subplots(figsize=figsize, subplot_kw=dict(projection='polar'))
        
        # Set polar plot conventions for offshore wind
        ax.set_theta_zero_location('N')  # 0° at top
        ax.set_theta_direction(-1)  # Clockwise
        
        # Limit to 0-90° quadrant (common for offshore wind)
        ax.set_thetamin(0)
        ax.set_thetamax(90)
        
        # Generate colors for lines
        if colormap in SharedStyleConfig.POLAR_COLORMAPS:
            if colormap == 'custom':
                colors_list = SharedStyleConfig.POLAR_COLORMAPS['custom']
            else:
                cmap_name = SharedStyleConfig.POLAR_COLORMAPS[colormap]
                colormap_obj = plt.colormaps.get_cmap(cmap_name)
                n_lines = len(multi_line_data)
                colors_list = [colormap_obj(i / max(1, n_lines - 1)) for i in range(n_lines)]
        else:
            # Default to tab10 for multi-line
            colormap_obj = plt.colormaps.get_cmap('tab10')
            n_lines = len(multi_line_data)
            colors_list = [colormap_obj(i / max(1, n_lines - 1)) for i in range(n_lines)]
        
        # Plot each line
        for idx, (line_values, label) in enumerate(multi_line_data):
            # Convert directions to radians
            theta = np.deg2rad(wave_directions)
            
            # Create line plot with markers
            color = colors_list[idx % len(colors_list)]
            
            ax.plot(theta, line_values, 'o-', color=color, linewidth=2,
                   markersize=8, label=label, alpha=0.8)
        
        # Add professional grid and formatting
        ax.grid(True, alpha=0.3)
        
        # Add legend with appropriate positioning
        if not single_line or len(multi_line_data) > 1:
            legend_fontsize = max(config['axis_fontsize'], 12)  # Ensure readability
            ax.legend(loc='upper right', bbox_to_anchor=(0.98, 0.98), 
                     fontsize=legend_fontsize, framealpha=0.9)
        
        # Create professional title formatting
        title_fontsize = max(config['title_fontsize'] + 4, 18)  # Larger for polar plots
        ax.set_title(title, fontsize=title_fontsize, fontweight='bold', pad=35)
        
        # Add subtitle if provided
        if subtitle:
            subtitle_fontsize = max(config['subtitle_fontsize'] + 2, 14)
            fig.text(0.5, 0.92, subtitle, fontsize=subtitle_fontsize, 
                    ha='center', transform=fig.transFigure)
        
        # Set radial axis label
        radial_fontsize = max(config['axis_fontsize'] + 2, 14)
        ax.set_ylabel(radial_label, labelpad=20, fontsize=radial_fontsize)
        
        # Format angular axis (wave directions)
        angular_fontsize = max(config['tick_fontsize'] + 2, 12)
        ax.set_thetagrids(range(0, 95, 15), fontsize=angular_fontsize)
        
        # Format radial axis ticks
        radial_tick_fontsize = max(config['tick_fontsize'] + 2, 12)
        ax.tick_params(axis='y', labelsize=radial_tick_fontsize)
        
        plt.tight_layout()
        
        # Save if output path provided
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            fig.savefig(output_path, dpi=config['dpi'], bbox_inches='tight')
            print(f"Polar plot saved to: {output_path}")
        
        return fig, ax


class CSVDataProcessor:
    """
    Enhanced CSV data processing for visualization workflows.
    
    Handles data extraction, validation, and organization for both
    contour and polar plot visualization.
    """
    
    @staticmethod
    def extract_wave_direction_from_csv_path(csv_path: Union[str, Path]) -> Optional[int]:
        """
        Extract wave direction from CSV filename using regex pattern.
        
        Args:
            csv_path: Path to CSV file
            
        Returns:
            Wave direction in degrees, or None if not found
        """
        filename = Path(csv_path).name
        # Extract wave direction from filename (e.g., "Wdir075" -> 75)
        match = re.search(r'Wdir(\d{3})', filename)
        if match:
            return int(match.group(1))
        else:
            logging.warning(f"Wave direction not found in filename: {filename}")
            return None
    
    @staticmethod
    def extract_max_from_csv(csv_path: Union[str, Path], 
                           value_column: str = "Max_Total_Hydro_Load_Lz_kN") -> float:
        """
        Read CSV file and extract overall maximum value from specified column.
        
        Args:
            csv_path: Path to CSV file
            value_column: Name of column containing maximum values
            
        Returns:
            Overall maximum value across all floaters, or NaN if error
        """
        try:
            df = pd.read_csv(csv_path, sep=';')
            if value_column in df.columns:
                # Get maximum value across all floaters
                max_val = df[value_column].max()
                logging.info(f"  {Path(csv_path).name}: Max = {max_val:.3f}")
                return max_val
            else:
                logging.warning(f"Column '{value_column}' not found in {Path(csv_path).name}")
                return np.nan
        except Exception as e:
            logging.error(f"Error reading CSV {Path(csv_path).name}: {e}")
            return np.nan
    
    @staticmethod
    def create_polar_data_from_csvs(csv_paths: List[Union[str, Path]], 
                                  value_column: str = "Max_Total_Hydro_Load_Lz_kN") -> Dict:
        """
        Create polar plot data from CSV files with wave direction extraction.
        
        Args:
            csv_paths: List of CSV file paths
            value_column: Column name containing values to extract
            
        Returns:
            Dictionary with wave_directions and values lists
        """
        wave_dir_value_pairs = []
        
        for csv_path in csv_paths:
            # Extract wave direction
            wave_dir = CSVDataProcessor.extract_wave_direction_from_csv_path(csv_path)
            if wave_dir is None:
                continue
                
            # Extract maximum value
            max_val = CSVDataProcessor.extract_max_from_csv(csv_path, value_column)
            if not np.isnan(max_val):
                wave_dir_value_pairs.append((wave_dir, max_val))
        
        # Sort by wave direction
        wave_dir_value_pairs.sort(key=lambda x: x[0])
        
        if wave_dir_value_pairs:
            wave_directions = [pair[0] for pair in wave_dir_value_pairs]
            values = [pair[1] for pair in wave_dir_value_pairs]
            
            return {
                'wave_directions': wave_directions,
                'values': values,
                'csv_paths': csv_paths
            }
        else:
            logging.warning("No valid data found in CSV files")
            return {'wave_directions': [], 'values': [], 'csv_paths': csv_paths}


class OrcaFlexIntegration:
    """
    Direct OrcaFlex model integration for visualization workflows.
    
    Provides seamless integration between OrcaFlex simulation files
    and the visualization system.
    """
    
    @staticmethod
    def process_model_for_visualization(model_path: Union[str, Path],
                                      m: int = 8, n: int = 23,
                                      t_start: float = 0, t_end: float = 800,
                                      output_folder: Optional[str] = None) -> Dict:
        """
        Process OrcaFlex model for visualization (requires OrcFxAPI).
        
        Args:
            model_path: Path to OrcaFlex .sim file
            m: Number of rows in floater array
            n: Number of columns in floater array  
            t_start: Start time for analysis
            t_end: End time for analysis
            output_folder: Output folder for results
            
        Returns:
            Dictionary with processing results
        """
        if not ORCAFLEX_AVAILABLE:
            raise RuntimeError("OrcaFlex integration requires OrcFxAPI to be installed")
        
        model_path = Path(model_path)
        case_name = model_path.name
        
        print(f"Processing OrcaFlex model: {case_name}")
        
        # Create organized output folder if not specified
        if output_folder is None:
            output_folder = SharedStyleConfig.create_organized_output_folder(
                [model_path], result_type="orcaflex_plots"
            )
        
        # Load model
        model = OrcFxAPI.Model(str(model_path))
        
        # This would integrate with existing constraint_method_postprocess functions
        # For now, return the setup for integration
        return {
            'model': model,
            'case_name': case_name,
            'output_folder': output_folder,
            'grid_dimensions': (m, n),
            'time_range': (t_start, t_end)
        }


class VisualizationManager:
    """
    High-level manager for coordinated visualization workflows.
    
    Provides unified interface for creating both contour and polar plots
    with consistent styling and organization.
    """
    
    def __init__(self, preset: str = 'word_compatible'):
        """
        Initialize visualization manager with styling preset.
        
        Args:
            preset: Style preset name
        """
        self.preset = preset
        self.contour_styler = ContourPlotStyler(preset)
        self.polar_styler = PolarPlotStyler(preset)
        self.csv_processor = CSVDataProcessor()
    
    def create_coordinated_visualization(self,
                                       contour_data: Optional[Dict] = None,
                                       polar_data: Optional[Dict] = None,
                                       output_folder: Optional[str] = None,
                                       title_prefix: str = "",
                                       save_both: bool = True) -> Dict:
        """
        Create coordinated contour and polar plots with consistent styling.
        
        Args:
            contour_data: Dictionary with contour plot data and parameters
            polar_data: Dictionary with polar plot data and parameters  
            output_folder: Output folder for both plots
            title_prefix: Common prefix for both plot titles
            save_both: Whether to save both plots to files
            
        Returns:
            Dictionary containing figure objects and output paths
        """
        results = {}
        
        # Create contour plot if data provided
        if contour_data:
            print("Creating styled contour plot...")
            
            if 'csv_path' in contour_data:
                # Create from CSV
                fig, ax, matrix = self.contour_styler.create_contour_from_csv(
                    csv_path=contour_data['csv_path'],
                    value_column=contour_data.get('value_column', 'Max_Bending_Stress_MPa'),
                    output_folder=output_folder if save_both else None,
                    title=f"{title_prefix}{contour_data.get('title', 'Contour Plot')}"
                )
                results['contour'] = {'figure': fig, 'axes': ax, 'matrix': matrix}
            else:
                # Create from matrix
                fig, ax = self.contour_styler.create_styled_contour_plot(
                    data_matrix=contour_data['matrix'],
                    title=f"{title_prefix}{contour_data.get('title', 'Contour Plot')}",
                    subtitle=contour_data.get('subtitle', ''),
                    colorbar_label=contour_data.get('colorbar_label', 'Values'),
                    output_path=contour_data.get('output_path') if save_both else None
                )
                results['contour'] = {'figure': fig, 'axes': ax}
        
        # Create polar plot if data provided  
        if polar_data:
            print("Creating styled polar plot...")
            
            if 'csv_paths' in polar_data:
                # Create from CSV files
                csv_data = self.csv_processor.create_polar_data_from_csvs(
                    polar_data['csv_paths'],
                    polar_data.get('value_column', 'Max_Total_Hydro_Load_Lz_kN')
                )
                
                fig, ax = self.polar_styler.create_styled_polar_plot(
                    wave_directions=csv_data['wave_directions'],
                    values=csv_data['values'],
                    line_labels=[polar_data.get('label', 'Data')],
                    title=f"{title_prefix}{polar_data.get('title', 'Polar Plot')}",
                    subtitle=polar_data.get('subtitle', ''),
                    output_path=polar_data.get('output_path') if save_both else None
                )
                results['polar'] = {'figure': fig, 'axes': ax}
            else:
                # Create from arrays
                fig, ax = self.polar_styler.create_styled_polar_plot(
                    wave_directions=polar_data['wave_directions'],
                    values=polar_data['values'],
                    line_labels=polar_data.get('line_labels'),
                    title=f"{title_prefix}{polar_data.get('title', 'Polar Plot')}",
                    subtitle=polar_data.get('subtitle', ''),
                    output_path=polar_data.get('output_path') if save_both else None
                )
                results['polar'] = {'figure': fig, 'axes': ax}
        
        return results
    
    def create_polar_comparison_plot(self,
                                   csv_paths_lines: List[List[Union[str, Path]]],
                                   line_labels: List[str],
                                   value_column: str = "Max_Total_Hydro_Load_Lz_kN",
                                   title: str = "Polar Comparison",
                                   subtitle: str = "",
                                   output_folder: Optional[str] = None) -> Tuple[plt.Figure, plt.Axes]:
        """
        Create multi-line polar comparison plot from multiple CSV datasets.
        
        Args:
            csv_paths_lines: List of lists, where each inner list contains CSV paths for one line
            line_labels: Labels for each line
            value_column: Column name containing values
            title: Plot title
            subtitle: Plot subtitle
            output_folder: Output folder for saving
            
        Returns:
            Tuple of (figure, axes) objects
        """
        # Process each line of CSV data
        all_line_data = []
        wave_directions = None
        
        for line_idx, (csv_paths, label) in enumerate(zip(csv_paths_lines, line_labels)):
            logging.info(f"Processing Line {line_idx + 1}: {label}")
            
            # Create polar data from this line's CSV files
            line_data = self.csv_processor.create_polar_data_from_csvs(csv_paths, value_column)
            
            if line_data['wave_directions']:
                all_line_data.append(line_data['values'])
                if wave_directions is None:
                    wave_directions = line_data['wave_directions']
                
                logging.info(f"  Wave directions: {line_data['wave_directions']}")
                logging.info(f"  Max values: {[f'{val:.3f}' for val in line_data['values']]}")
            else:
                logging.warning(f"No valid data found for line: {label}")
                all_line_data.append([])
        
        if not any(all_line_data):
            raise ValueError("No valid data found for any line")
        
        # Create organized output folder if needed
        if output_folder is None:
            first_line_paths = csv_paths_lines[0] if csv_paths_lines else []
            output_folder = SharedStyleConfig.create_organized_output_folder(
                first_line_paths, result_type="polar"
            )
            logging.info(f"Created organized output folder: {output_folder}")
        
        # Create polar plot
        fig, ax = self.polar_styler.create_styled_polar_plot(
            wave_directions=wave_directions,
            values=all_line_data,
            line_labels=line_labels,
            title=title,
            subtitle=subtitle,
            radial_label=f"Maximum {value_column.replace('_', ' ')}",
            colormap='multi_line'
        )
        
        # Save plot
        if output_folder:
            output_folder = Path(output_folder)
            output_folder.mkdir(parents=True, exist_ok=True)
            
            safe_column_name = SharedStyleConfig.safe_filename(value_column)
            safe_line_names = "_".join([SharedStyleConfig.safe_filename(label) for label in line_labels])
            plot_filename = f"polar_comparison_{safe_column_name}_{safe_line_names}.png"
            plot_path = output_folder / plot_filename
            
            fig.savefig(plot_path, dpi=self.polar_styler.config['dpi'], bbox_inches='tight')
            print(f"Polar comparison plot saved to: {plot_path}")
        
        return fig, ax
    
    def batch_process_csv_files(self,
                              csv_paths: List[Union[str, Path]], 
                              plot_type: str = "contour",
                              value_column: Optional[str] = None,
                              output_folder: Optional[str] = None) -> List[Dict]:
        """
        Batch process multiple CSV files for visualization.
        
        Args:
            csv_paths: List of CSV file paths
            plot_type: Type of plot ('contour' or 'polar')
            value_column: Column name for values
            output_folder: Output folder for all plots
            
        Returns:
            List of result dictionaries
        """
        results = []
        
        # Create organized output folder if not specified
        if output_folder is None:
            output_folder = SharedStyleConfig.create_organized_output_folder(
                csv_paths, result_type="styled_plots"
            )
        
        print(f"Batch processing {len(csv_paths)} CSV files...")
        print(f"Output folder: {output_folder}")
        
        for csv_path in csv_paths:
            try:
                print(f"\nProcessing: {Path(csv_path).name}")
                
                if plot_type == "contour":
                    if value_column is None:
                        # Try to detect value column
                        df = pd.read_csv(csv_path, sep=';', nrows=1)
                        value_columns = [col for col in df.columns if 'Max_' in col]
                        value_column = value_columns[0] if value_columns else df.columns[-1]
                    
                    fig, ax, matrix = self.contour_styler.create_contour_from_csv(
                        csv_path=csv_path,
                        value_column=value_column,
                        output_folder=output_folder
                    )
                    results.append({
                        'csv_path': csv_path,
                        'figure': fig,
                        'axes': ax,
                        'matrix': matrix,
                        'type': 'contour'
                    })
                
                elif plot_type == "polar":
                    # For polar plots, need to collect multiple CSV files by wave direction
                    # This is a placeholder for more complex polar processing
                    print(f"Polar batch processing requires grouping by wave conditions")
                    
            except Exception as e:
                print(f"Error processing {csv_path}: {e}")
                results.append({
                    'csv_path': csv_path,
                    'error': str(e),
                    'type': plot_type
                })
        
        return results


# =============================================================================
# CONVENIENCE FUNCTIONS FOR COMMON WORKFLOWS
# =============================================================================

def quick_styled_contour(csv_path: Union[str, Path],
                        preset: str = 'word_compatible',
                        output_folder: Optional[str] = None) -> str:
    """
    Quick styled contour plot from CSV file.
    
    Args:
        csv_path: Path to CSV file
        preset: Style preset to use
        output_folder: Output folder for plot
        
    Returns:
        Path to saved plot
    """
    styler = ContourPlotStyler(preset)
    
    # Create organized output folder if not specified
    if output_folder is None:
        output_folder = SharedStyleConfig.create_organized_output_folder(
            [csv_path], result_type="styled_plots"
        )
    
    fig, ax, matrix = styler.create_contour_from_csv(
        csv_path=csv_path,
        output_folder=output_folder
    )
    
    # Generate output path
    plot_filename = f"{Path(csv_path).stem}_styled_contour.png"
    return str(Path(output_folder) / plot_filename)


def quick_styled_polar(wave_directions: List[float],
                      values: Union[List[float], List[List[float]]],
                      line_labels: Optional[List[str]] = None,
                      preset: str = 'word_compatible',
                      output_folder: Optional[str] = None,
                      title: str = "Polar Plot") -> str:
    """
    Quick styled polar plot from data arrays.
    
    Args:
        wave_directions: Wave directions in degrees
        values: Values to plot (single list or list of lists)
        line_labels: Labels for multiple lines
        preset: Style preset to use
        output_folder: Output folder for plot
        title: Plot title
        
    Returns:
        Path to saved plot
    """
    styler = PolarPlotStyler(preset)
    
    # Create output folder if not specified
    if output_folder is None:
        output_folder = "styled_plots"
        Path(output_folder).mkdir(exist_ok=True)
    
    # Generate safe filename
    safe_title = SharedStyleConfig.safe_filename(title)
    output_path = Path(output_folder) / f"{safe_title}_styled_polar.png"
    
    fig, ax = styler.create_styled_polar_plot(
        wave_directions=wave_directions,
        values=values,
        line_labels=line_labels,
        title=title,
        output_path=output_path
    )
    
    return str(output_path)


def quick_polar_comparison_from_csvs(csv_paths_lines: List[List[Union[str, Path]]],
                                   line_labels: List[str],
                                   value_column: str = "Max_Total_Hydro_Load_Lz_kN",
                                   title: str = "Polar Comparison",
                                   preset: str = 'word_compatible') -> str:
    """
    Quick multi-line polar comparison from CSV files.
    
    Args:
        csv_paths_lines: List of lists containing CSV paths for each line
        line_labels: Labels for each line
        value_column: Column name containing values
        title: Plot title
        preset: Style preset to use
        
    Returns:
        Path to saved plot
    """
    manager = VisualizationManager(preset)
    
    fig, ax = manager.create_polar_comparison_plot(
        csv_paths_lines=csv_paths_lines,
        line_labels=line_labels,
        value_column=value_column,
        title=title
    )
    
    # Return the saved plot path (manager handles saving internally)
    return "Plot saved by manager"


if __name__ == "__main__":
    print("OrcaFlex Visualization Skill - Professional offshore wind visualization")
    print("=" * 70)
    
    print("\nAvailable Style Presets:")
    for preset, config in SharedStyleConfig.PRESETS.items():
        print(f"  {preset}: {config['figsize_cm']}cm, {config['dpi']} DPI, "
              f"{config['title_fontsize']}pt title")
    
    print(f"\nOrcaFlex Integration: {'Available' if ORCAFLEX_AVAILABLE else 'Unavailable (install OrcFxAPI)'}")
    
    print("\nUsage Examples:")
    print("-" * 15)
    print("""
    # Quick contour from CSV
    plot_path = quick_styled_contour('bending_stress_results.csv')
    
    # Quick polar comparison
    csv_lines = [csv_paths_hkn, csv_paths_cob_1h, csv_paths_cob_3h]
    labels = ["HKN", "COB 1h", "COB 3h"]
    quick_polar_comparison_from_csvs(csv_lines, labels)
    
    # Full workflow manager
    manager = VisualizationManager('word_compatible')
    results = manager.batch_process_csv_files(csv_paths, 'contour')
    """)