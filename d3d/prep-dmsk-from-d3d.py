import os
import numpy as np 
import damask
import time
import configparser

# some pre-requisites, after `source env/DAMASK.sh`
damask_root = "./"
# instantiate
config = configparser.ConfigParser()
# parse existing file
config.read(os.path.join(damask_root,'config.ini'))

# 1. input files (geometery, material, load)

# a. Geometry file

# geometry file (3d periodic grid)
size = np.ones(3)*1e-5
N_cells = config.getint('system', 'number_of_cells')
cells = [N_cells,N_cells,N_cells]
N_grains = config.getint('system', 'number_of_grains')

##seeds = damask.seeds.from_random(size,N_grains,cells)

grid = damask.GeomGrid.load_DREAM3D(
    os.path.join(damask_root,f'SingleRolledOut_64.dream3d'),
    feature_IDs=None,          # None = cell-wise (default)
    cell_data='CellData',      # explicit path if auto-detection fails
    phases='Phases',
    Euler_angles='EulerAngles',
    base_group=None,           # auto-detect; set manually if needed
).renumber()

grid.save(f'Polycrystal_{N_grains}_{cells[0]}x{cells[1]}x{cells[2]}')

# b. Material file
# material file has three sections (__homogenization__, __phase__, __material__)
material = damask.ConfigMaterial.load_DREAM3D(
    os.path.join(damask_root,f'SingleRolledOut_64.dream3d'),
    grain_data='Grain Data',     # or the correct group name
    phases='Phases',
    Euler_angles='EulerAngles',
)

#material = damask.YAML(homogenization={}, phase={}, material={})
#material = damask.YAML(homogenization={}, phase={})

hom_single = {
    'SX': {                            # (1) name of homogenization, SX->single crystal
        'N_constituents': 1,           # (2) components number
        'mechanical': {'type': 'pass'} # (3) type of homogenization
    }
}

material.update(homogenization=hom_single) # add to material.yaml file

phase_zr = {
    'Zirconium':{                                    # (1) name of your phase
        'lattice': 'hP',                             # (2) HCP lattice specific
        'c/a': '1.593',                             # Required for HCP
        'rho': '6511.0',                             # Required for HCP
        'mechanical': {                              # (3) mechanical properties
            'output': ['F', 'P', 'F_e', 'L_p', 'O'], # Your desired output quantities
            'elastic': {},
            'plastic': {}
        }
    }
}

alu_elast = damask.YAML.load(os.path.join(damask_root,'Hooke_Zr.yaml'))
alu_plast = damask.YAML.load(os.path.join(damask_root,'phenopowerlaw_Zr.yaml'))


phase_zr['Zirconium']['mechanical']['elastic']['type'] = alu_elast['type']
phase_zr['Zirconium']['mechanical']['elastic']['C_11'] = alu_elast['C_11']
phase_zr['Zirconium']['mechanical']['elastic']['C_12'] = alu_elast['C_12']
phase_zr['Zirconium']['mechanical']['elastic']['C_44'] = alu_elast['C_44']
phase_zr['Zirconium']['mechanical']['elastic']['C_33'] = alu_elast['C_33']
phase_zr['Zirconium']['mechanical']['elastic']['C_13'] = alu_elast['C_13']
phase_zr['Zirconium']['mechanical']['plastic'] = dict(alu_plast)

material.update(phase=phase_zr) # add to material.yaml file


hom_single = {
    'SX': {                            # (1) name of homogenization, SX->single crystal
        'N_constituents': 1,           # (2) components number
        'mechanical': {'type': 'pass'} # (3) type of homogenization
    }
}

material.update(homogenization=hom_single) # add to material.yaml file

phase_zr = {
    'Zirconium':{                                    # (1) name of your phase
        'lattice': 'hP',                             # (2) HCP lattice specific
        'c/a': '1.593',                             # Required for HCP
        'rho': '6511.0',                             # Required for HCP
        'mechanical': {                              # (3) mechanical properties
            'output': ['F', 'P', 'F_e', 'L_p', 'O'], # Your desired output quantities
            'elastic': {},
            'plastic': {}
        }
    }
}

alu_elast = damask.YAML.load(os.path.join(damask_root,'Hooke_Zr.yaml'))
alu_plast = damask.YAML.load(os.path.join(damask_root,'phenopowerlaw_Zr.yaml'))


phase_zr['Zirconium']['mechanical']['elastic']['type'] = alu_elast['type']
phase_zr['Zirconium']['mechanical']['elastic']['C_11'] = alu_elast['C_11']
phase_zr['Zirconium']['mechanical']['elastic']['C_12'] = alu_elast['C_12']
phase_zr['Zirconium']['mechanical']['elastic']['C_44'] = alu_elast['C_44']
phase_zr['Zirconium']['mechanical']['elastic']['C_33'] = alu_elast['C_33']
phase_zr['Zirconium']['mechanical']['elastic']['C_13'] = alu_elast['C_13']
phase_zr['Zirconium']['mechanical']['plastic'] = dict(alu_plast)
material.update(phase=phase_zr) # add to material.yaml file

#grid.save(f'Polycrystal_{N_grains}_{cells[0]}x{cells[1]}x{cells[2]}')
#print(grid)                    # cells, size, number of materials
#print(material)                # check the orientations

# Rename all constituent phase references
material = material.material_rename_phase({
    "Unknown Phase Type": "Zirconium",
    "Primary": "Zirconium"
})
material = material.material_rename_homogenization({
    "direct": "SX"
})
material.save('material.yaml')

# END
