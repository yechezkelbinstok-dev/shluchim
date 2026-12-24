# Who held what land, June 1947 to today: unit (prep_world.py) -> the country it is of, by date. A colony has its ruler's color, lighter, and no name of its own on the wide map.
_ = '1947-01-01'
def J(units, *steps): return {u: [(d, o) for d, o in steps] for u in units.split()}
def free(ruler, **k):                                                   # RULER, then itself from the day of independence
    return {u: [(_, ruler + ':' + u)] + [(d, u)] for d, us in ((d.strip('_').replace('_', '-'), v) for d, v in k.items()) for u in us.split()}
OWN = {}
# the Soviet Union, to the day it ended (the Baltic states: September 1991)
OWN |= J('EST LVA LTU', (_, 'SUN'), ('1991-09-06', None)); OWN |= J('BLR UKR MDA GEO ARM AZE KAZ KGZ TJK TKM UZB', (_, 'SUN'), ('1991-12-26', None)); OWN |= J('RUS', (_, 'SUN'), ('1991-12-26', 'RUS'))
OWN |= J('DDR', (_, 'DEU'), ('1949-10-07', 'DDR'), ('1990-10-03', 'DEU')); OWN |= J('SVK CZE', (_, 'CSK'), ('1993-01-01', None))
OWN |= J('SVN HRV', (_, 'YUG'), ('1991-06-25', None)); OWN |= J('MKD', (_, 'YUG'), ('1991-09-08', None)); OWN |= J('BIH', (_, 'YUG'), ('1992-03-03', None)); OWN |= J('SRB', (_, 'YUG'), ('2006-06-03', 'SRB')); OWN |= J('MNE', (_, 'YUG'), ('2006-06-03', 'MNE')); OWN |= J('KOS', (_, 'YUG'), ('2006-06-03', 'SRB'), ('2008-02-17', 'KOS'))
# Eretz Yisroel
OWN |= J('ISR', (_, 'GBR:PAL'), ('1948-05-14', 'ISR')); OWN |= J('WEB', (_, 'GBR:PAL'), ('1948-05-14', 'JOR'), ('1967-06-07', 'ISR')); OWN |= J('GAZ', (_, 'GBR:PAL'), ('1948-05-14', 'EGY'), ('1967-06-07', 'ISR')); OWN |= J('GOLAN', (_, 'SYR'), ('1967-06-10', 'ISR')); OWN |= J('SINAI', (_, 'EGY'), ('1967-06-08', 'ISR'), ('1982-04-25', 'EGY')); OWN |= J('SINAIW', (_, 'EGY'), ('1967-06-08', 'ISR'), ('1980-01-25', 'EGY'))
OWN |= J('EJ', (_, 'GBR:PAL'), ('1948-05-14', 'JOR'), ('1967-06-07', 'ISR')); OWN |= J('JSA', (_, 'SAU'), ('1965-08-09', 'JOR')); OWN |= J('JSB', (_, 'JOR'), ('1965-08-09', 'SAU'))
OWN |= J('CRM', (_, 'SUN'), ('1991-12-26', 'UKR'), ('2014-03-18', 'RUS')); OWN |= J('UKE', (_, 'SUN'), ('1991-12-26', 'UKR'), ('2022-09-30', 'RUS'))
OWN |= J('CMS', (_, 'GBR:NGA'), ('1961-10-01', 'CMR'))
# Asia
OWN |= J('IND', (_, 'GBR:IND'), ('1947-08-15', None)); OWN |= J('PAK', (_, 'GBR:IND'), ('1947-08-15', None)); OWN |= J('BGD', (_, 'GBR:IND'), ('1947-08-15', 'PAK'), ('1971-12-16', None)); OWN |= J('WNG', (_, 'NLD:IDN'), ('1963-05-01', 'IDN')); OWN |= J('BORNEO', (_, 'GBR:MYS'), ('1963-09-16', 'MYS')); OWN |= J('SGP', (_, 'GBR:SGP'), ('1963-09-16', 'MYS'), ('1965-08-09', None))
OWN |= J('VNM', (_, 'FRA:VNM'), ('1954-07-21', 'VNM')); OWN |= J('VNS', (_, 'FRA:VNM'), ('1954-07-21', 'VNS'), ('1975-04-30', 'VNM')); OWN |= J('PRK', (_, 'KOR'), ('1948-09-09', 'PRK')); OWN |= J('YMD', (_, 'GBR:YMD'), ('1967-11-30', 'YMD'), ('1990-05-22', 'YEM')); OWN |= J('TWN', (_, 'CHN'), ('1949-12-07', None)); OWN |= J('HKG', (_, 'GBR:HKG'), ('1997-07-01', 'CHN')); OWN |= J('MAC', (_, 'PRT:MAC'), ('1999-12-20', 'CHN')); OWN |= J('TLS', (_, 'PRT:TLS'), ('1975-12-07', 'IDN'), ('1999-10-25', 'TLS'))
OWN |= free('GBR', _1948_01_04='MMR', _1948_02_04='LKA', _1957_08_31='MYS', _1960_08_16='CYP', _1961_06_19='KWT', _1964_09_21='MLT', _1965_07_26='MDV', _1971_08_15='BHR', _1971_09_03='QAT', _1971_12_02='ARE', _1984_01_01='BRN'); OWN |= free('FRA', _1953_10_22='LAO', _1953_11_09='KHM'); OWN |= free('NLD', _1949_12_27='IDN')
# Africa
OWN |= free('FRA', _1956_03_02='MAR', _1956_03_20='TUN', _1958_10_02='GIN', _1960_01_01='CMR', _1960_04_27='TGO', _1960_06_26='MDG', _1960_08_01='BEN', _1960_08_03='NER', _1960_08_05='BFA', _1960_08_07='CIV', _1960_08_11='TCD', _1960_08_13='CAF', _1960_08_15='COG', _1960_08_17='GAB', _1960_08_20='SEN', _1960_09_22='MLI', _1960_11_28='MRT', _1962_07_05='DZA', _1975_07_06='COM', _1977_06_27='DJI')
OWN |= free('GBR', _1951_12_24='LBY', _1956_01_01='SDN', _1957_03_06='GHA', _1960_10_01='NGA', _1961_04_27='SLE', _1961_12_09='TZA', _1962_10_09='UGA', _1963_12_12='KEN', _1964_07_06='MWI', _1964_10_24='ZMB', _1965_02_18='GMB', _1965_11_11='ZWE', _1966_09_30='BWA', _1966_10_04='LSO', _1968_03_12='MUS', _1968_09_06='SWZ', _1976_06_29='SYC', _1960_07_01='SOM')
OWN |= J('SDS', (_, 'GBR:SDN'), ('1956-01-01', 'SDN'), ('2011-07-09', None)); OWN |= J('ERI', (_, 'GBR:ERI'), ('1952-09-15', 'ETH'), ('1993-05-24', None)); OWN |= J('NAM', (_, 'ZAF'), ('1990-03-21', None)); OWN |= J('SAH', (_, 'ESP:SAH'), ('1976-02-27', 'SAH'))
OWN |= free('BEL', _1960_06_30='COD', _1962_07_01='RWA BDI'); OWN |= free('PRT', _1974_09_24='GNB', _1975_06_25='MOZ', _1975_07_05='CPV', _1975_07_12='STP', _1975_11_11='AGO'); OWN |= free('ESP', _1968_10_12='GNQ')
# the Americas, and the sea
OWN |= J('NFL', (_, 'GBR:NFL'), ('1949-03-31', 'CAN')); OWN |= free('GBR', _1962_08_06='JAM', _1962_08_31='TTO', _1966_05_26='GUY', _1966_11_30='BRB', _1973_07_10='BHS', _1974_02_07='GRD', _1978_11_03='DMA', _1979_02_22='LCA', _1979_10_27='VCT', _1981_09_21='BLZ', _1981_11_01='ACA ACB', _1983_09_19='KNA', _1970_10_10='FJI', _1978_07_07='SLB'); OWN |= free('NLD', _1975_11_25='SUR'); OWN |= free('AUS', _1975_09_16='PNG'); OWN |= free('NZL', _1962_01_01='WSM')
for r, us in {'FRA': 'GUF NCL PYF REU MTQ GLP MYT ATF SPM MAF BLM WLF CLP', 'GBR': 'FLK SHN BMU TCA CYM VGB AIA MSR GIB JEY GGY IMN SGS PCN IOT', 'NLD': 'CUW ABW SXM NLY', 'USA': 'PRI VIR GUM MNP ASM JQI DQI FQI HQI WQI MQI BQI LQI KQI', 'DNK': 'GRL FRO', 'NOR': 'NSV NJM BVT', 'PRT': 'PMD PAZ', 'FIN': 'ALD', 'AUS': 'HMD CCK NFK CSI CXR ATC', 'NZL': 'COK NIU TKL', 'CHN': 'PFA'}.items(): OWN |= {u: [(_, r)] for u in us.split()}
def owner(u, day):
    o = u
    for d, w in OWN.get(u, ()):
        if d <= day: o = w or u
    return o
def days(): return sorted({d for v in OWN.values() for d, w in v if d > _})
# colors: one for each country, none like its neighbor's at any time (checked by world.py check); a color family each, as on a school atlas
PAL = {'g': '#c3d6b0', 'y': '#efe2ab', 'r': '#e9c5b4', 'v': '#d3c6de', 'b': '#bcd2da', 'o': '#efd1a2', 'm': '#e3c3cf', 't': '#b9d8c8', 'R': '#e0a59b'}; PICK = [k for k in PAL if k != 'R']      # (R: the Soviet Union's own soft red; the owner, note 154)
FIX = {'SUN': 'R', 'RUS': 'm', 'USA': 'g', 'CAN': 'v', 'GBR': 'r', 'FRA': 'v', 'DEU': 'b', 'POL': 'o', 'ISR': 'y', 'ESP': 'y', 'ITA': 't', 'CHN': 'y', 'AUS': 'o', 'BRA': 't', 'UKR': 'y', 'EGY': 'o', 'JOR': 'r', 'KAZ': 'o', 'ARG': 'b', 'MEX': 'o', 'IND': 'r', 'ZAF': 'y', 'JPN': 'b', 'SAU': 't', 'IRN': 'r', 'TUR': 'o', 'DZA': 'g', 'MAR': 'r', 'FIN': 't', 'MNG': 'b', 'NOR': 'o', 'IRL': 't'}
# names: what is written, where (else Natural Earth's own place for it), size on the map (3 biggest)
NAME = {'SUN': 'SOVIET UNION', 'RUS': 'RUSSIA', 'USA': 'UNITED STATES', 'GBR': 'UNITED\nKINGDOM', 'DEU': 'GERMANY', 'DDR': 'EAST\nGERMANY', 'WDE': 'WEST\nGERMANY', 'CSK': 'CZECHOSLOVAKIA', 'YUG': 'YUGOSLAVIA', 'CZE': 'CZECHIA', 'COD': 'DR CONGO', 'COG': 'CONGO', 'CAF': 'CENTRAL\nAFRICAN REP.', 'BIH': 'BOSNIA', 'ARE': 'UAE', 'DOM': 'DOMINICAN\nREPUBLIC', 'PNG': 'PAPUA\nNEW GUINEA', 'NZL': 'NEW\nZEALAND', 'KOR': 'SOUTH\nKOREA', 'PRK': 'NORTH\nKOREA', 'ZAF': 'SOUTH AFRICA', 'SAU': 'SAUDI ARABIA', 'MKD': 'MACEDONIA', 'SWZ': 'SWAZILAND', 'VNS': 'SOUTH\nVIETNAM', 'MMR': 'BURMA', 'CIV': 'IVORY\nCOAST', 'GRL': 'GREENLAND', 'LKA': 'SRI\nLANKA', 'YMD': 'SOUTH YEMEN', 'TWN': 'TAIWAN', 'SAH': 'WESTERN\nSAHARA', 'SDS': 'SOUTH\nSUDAN', 'GNB': 'GUINEA-\nBISSAU', 'SVK': 'SLOVAKIA', 'BFA': 'BURKINA\nFASO', 'GNQ': 'EQ. GUINEA', 'NLD': 'NETHER-\nLANDS', 'TLS': 'EAST TIMOR'}
