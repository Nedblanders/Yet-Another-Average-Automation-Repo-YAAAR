# SNMP MIB module (CISCO-ATM-CELL-LAYER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-CELL-LAYER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:56 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoAtmCellLayerMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 133)
)
if mibBuilder.loadTexts:
    ciscoAtmCellLayerMIB.setRevisions(
        ("2002-06-28 00:00",
         "2000-05-02 00:00",
         "1999-05-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAtmCellLayerMIB.setLastUpdated("200206280000Z")
if mibBuilder.loadTexts:
    ciscoAtmCellLayerMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmCellLayerMIB.setContactInfo("Cisco Systems Customer Service Postal : 170 W Tasman Drive San Jose, CA 95134 USA Tel : +1 800 553-NETS E-mail : cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmCellLayerMIB.setDescription("The MIB module to describe ATM cell layer objects and statistics of a physical line.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAtmCellLayerMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmCellLayerMIBObjects = _CiscoAtmCellLayerMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1)
)
_CaclConfig_ObjectIdentity = ObjectIdentity
caclConfig = _CaclConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1)
)
_CaclConfigTable_Object = MibTable
caclConfigTable = _CaclConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1)
)
if mibBuilder.loadTexts:
    caclConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    caclConfigTable.setDescription("The Atm cell layer configuration table. An entry in this table is automatically created for each entry in the ifTable which has an ifType of atm(37), and which is layered on top of a SONET,DS3 or DS1 interface on the ATM switch.")
_CaclConfigEntry_Object = MibTableRow
caclConfigEntry = _CaclConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1, 1)
)
caclConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caclConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    caclConfigEntry.setDescription("An entry in the caclConfigTable. The table is indexed by the ifIndex of the atm(37) interface.")


class _CaclNullCellHeader_Type(OctetString):
    """Custom type caclNullCellHeader based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
    )
    fixed_length = 4


_CaclNullCellHeader_Type.__name__ = "OctetString"
_CaclNullCellHeader_Object = MibTableColumn
caclNullCellHeader = _CaclNullCellHeader_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1, 1, 1),
    _CaclNullCellHeader_Type()
)
caclNullCellHeader.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caclNullCellHeader.setStatus("current")
if mibBuilder.loadTexts:
    caclNullCellHeader.setReference("ITU-T Recomendation I.432")
if mibBuilder.loadTexts:
    caclNullCellHeader.setDescription("The first four bytes of the ATM header to be used for Null cells. Generally, idle cells are inserted into a cell stream as a mechanism for rate adaptation between the ATM data link layer and the physical layer. The header fields: Generic flow control,Payload type and Cell Loss Priority can be specified in the value of this object. It applies to both transmitted as well as received cells.")


class _CaclNullCellPayload_Type(Unsigned32):
    """Custom type caclNullCellPayload based on Unsigned32"""
    defaultValue = 106

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CaclNullCellPayload_Type.__name__ = "Unsigned32"
_CaclNullCellPayload_Object = MibTableColumn
caclNullCellPayload = _CaclNullCellPayload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1, 1, 2),
    _CaclNullCellPayload_Type()
)
caclNullCellPayload.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caclNullCellPayload.setStatus("current")
if mibBuilder.loadTexts:
    caclNullCellPayload.setReference("ITU-T Recomendation I.432")
if mibBuilder.loadTexts:
    caclNullCellPayload.setDescription("Null cell Payload definition. The idle cell information field can be specified in this object. It applies to both transmitted as well as received cells. The default value is 0x6A.")


class _CaclHecCosetEnable_Type(TruthValue):
    """Custom type caclHecCosetEnable based on TruthValue"""
    defaultValue = 1


_CaclHecCosetEnable_Type.__name__ = "TruthValue"
_CaclHecCosetEnable_Object = MibTableColumn
caclHecCosetEnable = _CaclHecCosetEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1, 1, 3),
    _CaclHecCosetEnable_Type()
)
caclHecCosetEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caclHecCosetEnable.setStatus("current")
if mibBuilder.loadTexts:
    caclHecCosetEnable.setReference("ITU-T Recomendation I.432")
if mibBuilder.loadTexts:
    caclHecCosetEnable.setDescription("If enabled, the algorithm of Coset Polynomial Addition is applied to do header error check calculations. It applies to transmitted as well as received cells.")


class _CaclPayloadScramblingEnable_Type(TruthValue):
    """Custom type caclPayloadScramblingEnable based on TruthValue"""
    defaultValue = 1


_CaclPayloadScramblingEnable_Type.__name__ = "TruthValue"
_CaclPayloadScramblingEnable_Object = MibTableColumn
caclPayloadScramblingEnable = _CaclPayloadScramblingEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1, 1, 4),
    _CaclPayloadScramblingEnable_Type()
)
caclPayloadScramblingEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    caclPayloadScramblingEnable.setStatus("current")
if mibBuilder.loadTexts:
    caclPayloadScramblingEnable.setReference("ITU-T Recomendation I.432")
if mibBuilder.loadTexts:
    caclPayloadScramblingEnable.setDescription("An indication of whether Payload Scrambling is enabled.")


class _CaclTimeElapsed_Type(Integer32):
    """Custom type caclTimeElapsed based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 899),
    )


_CaclTimeElapsed_Type.__name__ = "Integer32"
_CaclTimeElapsed_Object = MibTableColumn
caclTimeElapsed = _CaclTimeElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1, 1, 5),
    _CaclTimeElapsed_Type()
)
caclTimeElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclTimeElapsed.setStatus("current")
if mibBuilder.loadTexts:
    caclTimeElapsed.setDescription("The number of seconds that have elapsed since the beginning of the near end current error- measurement period. If, for some reason, such as an adjustment in the system's time-of-day clock, the current interval exceeds the maximum value, the agent will return the maximum value.")


class _CaclValidIntervals_Type(Integer32):
    """Custom type caclValidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CaclValidIntervals_Type.__name__ = "Integer32"
_CaclValidIntervals_Object = MibTableColumn
caclValidIntervals = _CaclValidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1, 1, 6),
    _CaclValidIntervals_Type()
)
caclValidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclValidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    caclValidIntervals.setDescription("The number of previous near end intervals for which data was collected. The value will be 96 unless the interface was brought online within the last 24 hours, in which case the value will be the number of complete 15 minute near end intervals since the interface has been online. In the case where the agent is a proxy, it is possible that some intervals are unavailable. In this case, this interval is the maximum interval number for which data is available.")


class _CaclInvalidIntervals_Type(Integer32):
    """Custom type caclInvalidIntervals based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CaclInvalidIntervals_Type.__name__ = "Integer32"
_CaclInvalidIntervals_Object = MibTableColumn
caclInvalidIntervals = _CaclInvalidIntervals_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 1, 1, 1, 7),
    _CaclInvalidIntervals_Type()
)
caclInvalidIntervals.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInvalidIntervals.setStatus("current")
if mibBuilder.loadTexts:
    caclInvalidIntervals.setDescription("The number of near end intervals in the range from 0 to caclValidIntervals for which no data is available. This object will typically be zero except in cases where the data for some intervals are not available (e.g., in proxy situations).")
_CaclStats_ObjectIdentity = ObjectIdentity
caclStats = _CaclStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2)
)
_CaclStatsTable_Object = MibTable
caclStatsTable = _CaclStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1)
)
if mibBuilder.loadTexts:
    caclStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caclStatsTable.setDescription("The ATM Cell layer stats table is for the cell layer over a physical line. There is an entry for each SONET, DS3 or DS1 line. The table maintains objects that apply to ATM end-systems, as well as objects that apply only to ATM switches. In all the following descriptions of objects, CLP-0 means Cell Loss Priority = 0, and CLP-1 means Cell Loss Priority = 1. ATM cells with CLP=0 have a higher priority in regard to cell loss than ATM cells with CLP=1. Therefore, during resource congestions, CLP=1 cells are dropped before any CLP=0 cell is dropped. Ingress direction means coming from network to the switch. Egress direction means going from switch to the network.")
_CaclStatsEntry_Object = MibTableRow
caclStatsEntry = _CaclStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1)
)
caclStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    caclStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caclStatsEntry.setDescription("An entry for the ATM Cell layer statistics for a physical line. These are realtime statistics which are collected per cell layer over a physical line. Entries are created automatically for each line. The table is indexed by the ifIndex value of the atm(37) interface.")
_CaclInRcvCLP0Cells_Type = Counter32
_CaclInRcvCLP0Cells_Object = MibTableColumn
caclInRcvCLP0Cells = _CaclInRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 1),
    _CaclInRcvCLP0Cells_Type()
)
caclInRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclInRcvCLP0Cells.setDescription("The number of cells received on the interface with CLP0 bit set.")
_CaclInRcvCLP1Cells_Type = Counter32
_CaclInRcvCLP1Cells_Object = MibTableColumn
caclInRcvCLP1Cells = _CaclInRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 2),
    _CaclInRcvCLP1Cells_Type()
)
caclInRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclInRcvCLP1Cells.setDescription("The number of cells received on the interface with CLP1 bit set.")
_CaclInValidOAMCells_Type = Counter32
_CaclInValidOAMCells_Object = MibTableColumn
caclInValidOAMCells = _CaclInValidOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 3),
    _CaclInValidOAMCells_Type()
)
caclInValidOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInValidOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInValidOAMCells.setDescription("The number of valid Operation and Maintainance(OAM) cells received on the interface.")
_CaclInErrOAMCells_Type = Counter32
_CaclInErrOAMCells_Object = MibTableColumn
caclInErrOAMCells = _CaclInErrOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 4),
    _CaclInErrOAMCells_Type()
)
caclInErrOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInErrOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInErrOAMCells.setDescription("The number of errored OAM cells received on the interface.")
_CaclInGfcCells_Type = Counter32
_CaclInGfcCells_Object = MibTableColumn
caclInGfcCells = _CaclInGfcCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 5),
    _CaclInGfcCells_Type()
)
caclInGfcCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInGfcCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInGfcCells.setDescription("The number of non-zero GFC cells received on the interface.")
_CaclInVpiVciErrCells_Type = Counter32
_CaclInVpiVciErrCells_Object = MibTableColumn
caclInVpiVciErrCells = _CaclInVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 6),
    _CaclInVpiVciErrCells_Type()
)
caclInVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInVpiVciErrCells.setDescription("The number of cells received from the interface with unknown Vpi/Vci values.")


class _CaclInLastUnknVpi_Type(Integer32):
    """Custom type caclInLastUnknVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CaclInLastUnknVpi_Type.__name__ = "Integer32"
_CaclInLastUnknVpi_Object = MibTableColumn
caclInLastUnknVpi = _CaclInLastUnknVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 7),
    _CaclInLastUnknVpi_Type()
)
caclInLastUnknVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInLastUnknVpi.setStatus("current")
if mibBuilder.loadTexts:
    caclInLastUnknVpi.setDescription("The last unknown Vpi value. This object is valid only if 'caclInVpiVciErrCells' is non-zero.")


class _CaclInLastUnknVci_Type(Integer32):
    """Custom type caclInLastUnknVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaclInLastUnknVci_Type.__name__ = "Integer32"
_CaclInLastUnknVci_Object = MibTableColumn
caclInLastUnknVci = _CaclInLastUnknVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 8),
    _CaclInLastUnknVci_Type()
)
caclInLastUnknVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInLastUnknVci.setStatus("current")
if mibBuilder.loadTexts:
    caclInLastUnknVci.setDescription("The last unknown Vci value. This object is valid only if 'caclInVpiVciErrCells' is non-zero.")
_CaclInXmtCLP0Cells_Type = Counter32
_CaclInXmtCLP0Cells_Object = MibTableColumn
caclInXmtCLP0Cells = _CaclInXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 9),
    _CaclInXmtCLP0Cells_Type()
)
caclInXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclInXmtCLP0Cells.setDescription("The number of CLP0 cells received from the interface and transmitted to the switch fabric.")
_CaclInXmtCLP1Cells_Type = Counter32
_CaclInXmtCLP1Cells_Object = MibTableColumn
caclInXmtCLP1Cells = _CaclInXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 10),
    _CaclInXmtCLP1Cells_Type()
)
caclInXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclInXmtCLP1Cells.setDescription("The number of CLP1 cells received from the interface and transmitted to the switch fabric.")
_CaclInValidRMCells_Type = Counter32
_CaclInValidRMCells_Object = MibTableColumn
caclInValidRMCells = _CaclInValidRMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 11),
    _CaclInValidRMCells_Type()
)
caclInValidRMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInValidRMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInValidRMCells.setDescription("The number of Valid RM cells received from the interface.")
_CaclInRcvIdleCells_Type = Counter32
_CaclInRcvIdleCells_Object = MibTableColumn
caclInRcvIdleCells = _CaclInRcvIdleCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 12),
    _CaclInRcvIdleCells_Type()
)
caclInRcvIdleCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInRcvIdleCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInRcvIdleCells.setDescription("The number of idle cells received from the interface.")
_CaclInHecErrDiscCells_Type = Counter32
_CaclInHecErrDiscCells_Object = MibTableColumn
caclInHecErrDiscCells = _CaclInHecErrDiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 13),
    _CaclInHecErrDiscCells_Type()
)
caclInHecErrDiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInHecErrDiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInHecErrDiscCells.setDescription("Header Error Check (HEC) calculation is used to provide error detection and correction from the ATM cell header. This object is the number of received cells which were discarded because they had HEC errors.")
_CaclInHecErrCorrectedCells_Type = Counter32
_CaclInHecErrCorrectedCells_Object = MibTableColumn
caclInHecErrCorrectedCells = _CaclInHecErrCorrectedCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 14),
    _CaclInHecErrCorrectedCells_Type()
)
caclInHecErrCorrectedCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInHecErrCorrectedCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInHecErrCorrectedCells.setDescription("The number of received cells which had HEC errors that were corrected.")
_CaclInUpcCLP0DiscCells_Type = Counter32
_CaclInUpcCLP0DiscCells_Object = MibTableColumn
caclInUpcCLP0DiscCells = _CaclInUpcCLP0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 15),
    _CaclInUpcCLP0DiscCells_Type()
)
caclInUpcCLP0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInUpcCLP0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInUpcCLP0DiscCells.setDescription("In order to allocate resources fairly among different users, networks police traffic at resource access points. The traffic enforcement or policing taken at a UNI is called Usage Parameter Control (UPC). This is the counter associated with the number of CLP0 cells discarded due to policing.")
_CaclInUpcTotalDiscCells_Type = Counter32
_CaclInUpcTotalDiscCells_Object = MibTableColumn
caclInUpcTotalDiscCells = _CaclInUpcTotalDiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 16),
    _CaclInUpcTotalDiscCells_Type()
)
caclInUpcTotalDiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInUpcTotalDiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInUpcTotalDiscCells.setDescription("The total number of cells(CLP0+1) discarded due to policing.")
_CaclInUpcTotalNonCompCells_Type = Counter32
_CaclInUpcTotalNonCompCells_Object = MibTableColumn
caclInUpcTotalNonCompCells = _CaclInUpcTotalNonCompCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 17),
    _CaclInUpcTotalNonCompCells_Type()
)
caclInUpcTotalNonCompCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclInUpcTotalNonCompCells.setStatus("current")
if mibBuilder.loadTexts:
    caclInUpcTotalNonCompCells.setDescription("The number of non-compliant cells (cells that are not compliant to a specific traffic profile) discarded due to policing.")
_CaclOutXmtCLP0Cells_Type = Counter32
_CaclOutXmtCLP0Cells_Object = MibTableColumn
caclOutXmtCLP0Cells = _CaclOutXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 18),
    _CaclOutXmtCLP0Cells_Type()
)
caclOutXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutXmtCLP0Cells.setDescription("The number of CLP0 cells transmitted to interface.")
_CaclOutXmtCLP1Cells_Type = Counter32
_CaclOutXmtCLP1Cells_Object = MibTableColumn
caclOutXmtCLP1Cells = _CaclOutXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 19),
    _CaclOutXmtCLP1Cells_Type()
)
caclOutXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutXmtCLP1Cells.setDescription("The number of CLP1 cells transmitted to interface.")
_CaclOutValidOAMCells_Type = Counter32
_CaclOutValidOAMCells_Object = MibTableColumn
caclOutValidOAMCells = _CaclOutValidOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 20),
    _CaclOutValidOAMCells_Type()
)
caclOutValidOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutValidOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutValidOAMCells.setDescription("The number of Operartion and Maintainance(OAM) cells received by the interface from the switch fabric.")
_CaclOutErrOAMCells_Type = Counter32
_CaclOutErrOAMCells_Object = MibTableColumn
caclOutErrOAMCells = _CaclOutErrOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 21),
    _CaclOutErrOAMCells_Type()
)
caclOutErrOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutErrOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutErrOAMCells.setDescription("The number of errored OAM cells received by the interface from the switch fabric.")
_CaclOutVpiVciErrCells_Type = Counter32
_CaclOutVpiVciErrCells_Object = MibTableColumn
caclOutVpiVciErrCells = _CaclOutVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 22),
    _CaclOutVpiVciErrCells_Type()
)
caclOutVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutVpiVciErrCells.setDescription("The number of cells with unknown vpi vci value in received by the interface from the switch fabric.")
_CaclOutRcvCLP0Cells_Type = Counter32
_CaclOutRcvCLP0Cells_Object = MibTableColumn
caclOutRcvCLP0Cells = _CaclOutRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 23),
    _CaclOutRcvCLP0Cells_Type()
)
caclOutRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutRcvCLP0Cells.setDescription("The number of CLP0 cells received by the interface from the switch fabric.")
_CaclOutRcvCLP1Cells_Type = Counter32
_CaclOutRcvCLP1Cells_Object = MibTableColumn
caclOutRcvCLP1Cells = _CaclOutRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 24),
    _CaclOutRcvCLP1Cells_Type()
)
caclOutRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutRcvCLP1Cells.setDescription("The number of CLP1 cells received by the interface from the switch fabric.")
_CaclOutRcvValidRMCells_Type = Counter32
_CaclOutRcvValidRMCells_Object = MibTableColumn
caclOutRcvValidRMCells = _CaclOutRcvValidRMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 25),
    _CaclOutRcvValidRMCells_Type()
)
caclOutRcvValidRMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutRcvValidRMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutRcvValidRMCells.setDescription("The number of Valid RM cells received by the interface from the switch fabric.")
_CaclOutRcvIdleCells_Type = Counter32
_CaclOutRcvIdleCells_Object = MibTableColumn
caclOutRcvIdleCells = _CaclOutRcvIdleCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 26),
    _CaclOutRcvIdleCells_Type()
)
caclOutRcvIdleCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclOutRcvIdleCells.setStatus("current")
if mibBuilder.loadTexts:
    caclOutRcvIdleCells.setDescription("The number of idle cells received by the interface from the switch fabric.")
_CaclHInRcvCLP0Cells_Type = Counter64
_CaclHInRcvCLP0Cells_Object = MibTableColumn
caclHInRcvCLP0Cells = _CaclHInRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 27),
    _CaclHInRcvCLP0Cells_Type()
)
caclHInRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHInRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHInRcvCLP0Cells.setDescription("The 64-bit version of caclInRcvCLP0Cells.")
_CaclHInRcvCLP1Cells_Type = Counter64
_CaclHInRcvCLP1Cells_Object = MibTableColumn
caclHInRcvCLP1Cells = _CaclHInRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 28),
    _CaclHInRcvCLP1Cells_Type()
)
caclHInRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHInRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHInRcvCLP1Cells.setDescription("The 64-bit version of caclnRcvCLP1Cells.")
_CaclHOutXmtCLP0Cells_Type = Counter64
_CaclHOutXmtCLP0Cells_Object = MibTableColumn
caclHOutXmtCLP0Cells = _CaclHOutXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 29),
    _CaclHOutXmtCLP0Cells_Type()
)
caclHOutXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHOutXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHOutXmtCLP0Cells.setDescription("The 64-bit version of caclOutXmtCLP0Cells.")
_CaclHOutXmtCLP1Cells_Type = Counter64
_CaclHOutXmtCLP1Cells_Object = MibTableColumn
caclHOutXmtCLP1Cells = _CaclHOutXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 30),
    _CaclHOutXmtCLP1Cells_Type()
)
caclHOutXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHOutXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHOutXmtCLP1Cells.setDescription("The 64-bit version of caclOutXmtCLP1Cells.")
_CaclHighInRcvCLP0Cells_Type = Counter32
_CaclHighInRcvCLP0Cells_Object = MibTableColumn
caclHighInRcvCLP0Cells = _CaclHighInRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 31),
    _CaclHighInRcvCLP0Cells_Type()
)
caclHighInRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighInRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighInRcvCLP0Cells.setDescription("The upper 32 bit of the number of cells received on the interface with CLP0 bit set.")
_CaclHighInRcvCLP1Cells_Type = Counter32
_CaclHighInRcvCLP1Cells_Object = MibTableColumn
caclHighInRcvCLP1Cells = _CaclHighInRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 32),
    _CaclHighInRcvCLP1Cells_Type()
)
caclHighInRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighInRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighInRcvCLP1Cells.setDescription("The upper 32 bit of the number of cells received on the interface with CLP1 bit set.")
_CaclHighInValidOAMCells_Type = Counter32
_CaclHighInValidOAMCells_Object = MibTableColumn
caclHighInValidOAMCells = _CaclHighInValidOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 33),
    _CaclHighInValidOAMCells_Type()
)
caclHighInValidOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighInValidOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighInValidOAMCells.setDescription("The upper 32 bit of the number of valid Operation and Maintainance(OAM) cells received on the interface.")
_CaclHighInVpiVciErrCells_Type = Counter32
_CaclHighInVpiVciErrCells_Object = MibTableColumn
caclHighInVpiVciErrCells = _CaclHighInVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 34),
    _CaclHighInVpiVciErrCells_Type()
)
caclHighInVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighInVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighInVpiVciErrCells.setDescription("The upper 32 bit of the number of cells received from the interface with unknown Vpi/Vci values.")
_CaclHighInXmtCLP0Cells_Type = Counter32
_CaclHighInXmtCLP0Cells_Object = MibTableColumn
caclHighInXmtCLP0Cells = _CaclHighInXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 35),
    _CaclHighInXmtCLP0Cells_Type()
)
caclHighInXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighInXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighInXmtCLP0Cells.setDescription("The upper 32 bit of the number of CLP0 cells received from the interface and transmitted to the switch fabric.")
_CaclHighInXmtCLP1Cells_Type = Counter32
_CaclHighInXmtCLP1Cells_Object = MibTableColumn
caclHighInXmtCLP1Cells = _CaclHighInXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 36),
    _CaclHighInXmtCLP1Cells_Type()
)
caclHighInXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighInXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighInXmtCLP1Cells.setDescription("The upper 32 bit of the number of CLP1 cells received from the interface and transmitted to the switch fabric.")
_CaclHighInHecErrDiscCells_Type = Counter32
_CaclHighInHecErrDiscCells_Object = MibTableColumn
caclHighInHecErrDiscCells = _CaclHighInHecErrDiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 37),
    _CaclHighInHecErrDiscCells_Type()
)
caclHighInHecErrDiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighInHecErrDiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighInHecErrDiscCells.setDescription("Header Error Check (HEC) calculation is used to provide error detection and correction from the ATM cell header. This object is the upper 32 bit of the number of received cells which were discarded because they had HEC errors.")
_CaclHighInHecErrCorrectedCells_Type = Counter32
_CaclHighInHecErrCorrectedCells_Object = MibTableColumn
caclHighInHecErrCorrectedCells = _CaclHighInHecErrCorrectedCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 38),
    _CaclHighInHecErrCorrectedCells_Type()
)
caclHighInHecErrCorrectedCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighInHecErrCorrectedCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighInHecErrCorrectedCells.setDescription("The upper 32 bit of the number of received cells which had HEC errors that were corrected.")
_CaclHighOutXmtCLP0Cells_Type = Counter32
_CaclHighOutXmtCLP0Cells_Object = MibTableColumn
caclHighOutXmtCLP0Cells = _CaclHighOutXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 39),
    _CaclHighOutXmtCLP0Cells_Type()
)
caclHighOutXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighOutXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighOutXmtCLP0Cells.setDescription("The upper 32 bit of the number of CLP0 cells transmitted to interface.")
_CaclHighOutXmtCLP1Cells_Type = Counter32
_CaclHighOutXmtCLP1Cells_Object = MibTableColumn
caclHighOutXmtCLP1Cells = _CaclHighOutXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 40),
    _CaclHighOutXmtCLP1Cells_Type()
)
caclHighOutXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighOutXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighOutXmtCLP1Cells.setDescription("The upper 32 bit of the number of CLP1 cells transmitted to interface.")
_CaclHighOutValidOAMCells_Type = Counter32
_CaclHighOutValidOAMCells_Object = MibTableColumn
caclHighOutValidOAMCells = _CaclHighOutValidOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 41),
    _CaclHighOutValidOAMCells_Type()
)
caclHighOutValidOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighOutValidOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighOutValidOAMCells.setDescription("The upper 32 bit of the number of Operartion and Maintainance(OAM) cells received by the interface from the switch fabric.")
_CaclHighOutRcvCLP0Cells_Type = Counter32
_CaclHighOutRcvCLP0Cells_Object = MibTableColumn
caclHighOutRcvCLP0Cells = _CaclHighOutRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 42),
    _CaclHighOutRcvCLP0Cells_Type()
)
caclHighOutRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighOutRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighOutRcvCLP0Cells.setDescription("The upper 32 bit of the number of CLP0 cells received by the interface from the switch fabric.")
_CaclHighOutRcvCLP1Cells_Type = Counter32
_CaclHighOutRcvCLP1Cells_Object = MibTableColumn
caclHighOutRcvCLP1Cells = _CaclHighOutRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 1, 1, 43),
    _CaclHighOutRcvCLP1Cells_Type()
)
caclHighOutRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighOutRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighOutRcvCLP1Cells.setDescription("The upper 32 bit of the number of CLP1 cells received by the interface from the switch fabric.")
_CaclIntervalStatsTable_Object = MibTable
caclIntervalStatsTable = _CaclIntervalStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2)
)
if mibBuilder.loadTexts:
    caclIntervalStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalStatsTable.setDescription("The ATM Cell layer interval stats table. This table contains statistics for the current (incomplete) interval and upto 96 previous (completed) 15-minute intervals.")
_CaclIntervalStatsEntry_Object = MibTableRow
caclIntervalStatsEntry = _CaclIntervalStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1)
)
caclIntervalStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-CELL-LAYER-MIB", "caclIntervalNumber"),
)
if mibBuilder.loadTexts:
    caclIntervalStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalStatsEntry.setDescription("An entry for the ATM Cell layer interval statistics for a physical line. Entries are created automatically for each line. The table is indexed by the ifIndex and interval number. Interval number 0 is the current interval being collected.")


class _CaclIntervalNumber_Type(Integer32):
    """Custom type caclIntervalNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 96),
    )


_CaclIntervalNumber_Type.__name__ = "Integer32"
_CaclIntervalNumber_Object = MibTableColumn
caclIntervalNumber = _CaclIntervalNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 1),
    _CaclIntervalNumber_Type()
)
caclIntervalNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    caclIntervalNumber.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalNumber.setDescription("A number between 0 and 96, where 1 is the most recently completed 15 minute interval and 96 is the 15 minutes interval completed 23 hours and 45 minutes prior to interval 1. 0 means the current interval being collected.")
_CaclIntervalInRcvCLP0Cells_Type = Gauge32
_CaclIntervalInRcvCLP0Cells_Object = MibTableColumn
caclIntervalInRcvCLP0Cells = _CaclIntervalInRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 2),
    _CaclIntervalInRcvCLP0Cells_Type()
)
caclIntervalInRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInRcvCLP0Cells.setDescription("The number of cells received on the interface with CLP0 bit set during 15 minute interval.")
_CaclIntervalInRcvCLP1Cells_Type = Gauge32
_CaclIntervalInRcvCLP1Cells_Object = MibTableColumn
caclIntervalInRcvCLP1Cells = _CaclIntervalInRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 3),
    _CaclIntervalInRcvCLP1Cells_Type()
)
caclIntervalInRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInRcvCLP1Cells.setDescription("The number of cells received on the interface with CLP1 bit set during 15 minute interval.")
_CaclIntervalInValidOAMCells_Type = Gauge32
_CaclIntervalInValidOAMCells_Object = MibTableColumn
caclIntervalInValidOAMCells = _CaclIntervalInValidOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 4),
    _CaclIntervalInValidOAMCells_Type()
)
caclIntervalInValidOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInValidOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInValidOAMCells.setDescription("The number of valid Operation and Maintainance(OAM) cells received on the interface during 15 minute interval.")
_CaclIntervalInErrOAMCells_Type = Gauge32
_CaclIntervalInErrOAMCells_Object = MibTableColumn
caclIntervalInErrOAMCells = _CaclIntervalInErrOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 5),
    _CaclIntervalInErrOAMCells_Type()
)
caclIntervalInErrOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInErrOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInErrOAMCells.setDescription("The number of errored OAM cells received on the interface during 15 minute interval.")
_CaclIntervalInGfcCells_Type = Gauge32
_CaclIntervalInGfcCells_Object = MibTableColumn
caclIntervalInGfcCells = _CaclIntervalInGfcCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 6),
    _CaclIntervalInGfcCells_Type()
)
caclIntervalInGfcCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInGfcCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInGfcCells.setDescription("The number of non-zero GFC cells received on the interface during 15 minute interval.")
_CaclIntervalInVpiVciErrCells_Type = Gauge32
_CaclIntervalInVpiVciErrCells_Object = MibTableColumn
caclIntervalInVpiVciErrCells = _CaclIntervalInVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 7),
    _CaclIntervalInVpiVciErrCells_Type()
)
caclIntervalInVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInVpiVciErrCells.setDescription("The number of cells received from the interface with unknown Vpi/Vci values during 15 minute interval.")


class _CaclIntervalInLastUnknVpi_Type(Integer32):
    """Custom type caclIntervalInLastUnknVpi based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_CaclIntervalInLastUnknVpi_Type.__name__ = "Integer32"
_CaclIntervalInLastUnknVpi_Object = MibTableColumn
caclIntervalInLastUnknVpi = _CaclIntervalInLastUnknVpi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 8),
    _CaclIntervalInLastUnknVpi_Type()
)
caclIntervalInLastUnknVpi.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInLastUnknVpi.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInLastUnknVpi.setDescription("The last unknown Vpi value during 15 minute interval. This object is valid only if the value of 'caclIntervalInVpiVciErrCells' for the same interval is non-zero.")


class _CaclIntervalInLastUnknVci_Type(Integer32):
    """Custom type caclIntervalInLastUnknVci based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CaclIntervalInLastUnknVci_Type.__name__ = "Integer32"
_CaclIntervalInLastUnknVci_Object = MibTableColumn
caclIntervalInLastUnknVci = _CaclIntervalInLastUnknVci_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 9),
    _CaclIntervalInLastUnknVci_Type()
)
caclIntervalInLastUnknVci.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInLastUnknVci.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInLastUnknVci.setDescription("The last unknown Vci value during 15 minute interval. This object is valid only if the value of 'caclIntervalInVpiVciErrCells' for the same interval is non-zero.")
_CaclIntervalInXmtCLP0Cells_Type = Gauge32
_CaclIntervalInXmtCLP0Cells_Object = MibTableColumn
caclIntervalInXmtCLP0Cells = _CaclIntervalInXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 10),
    _CaclIntervalInXmtCLP0Cells_Type()
)
caclIntervalInXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInXmtCLP0Cells.setDescription("The number of CLP0 cells received from the interface and transmitted to the switch fabric during 15 minute interval.")
_CaclIntervalInXmtCLP1Cells_Type = Gauge32
_CaclIntervalInXmtCLP1Cells_Object = MibTableColumn
caclIntervalInXmtCLP1Cells = _CaclIntervalInXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 11),
    _CaclIntervalInXmtCLP1Cells_Type()
)
caclIntervalInXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInXmtCLP1Cells.setDescription("The number of CLP1 cells received from the interface and transmitted to the switch fabric during 15 minute interval.")
_CaclIntervalInValidRMCells_Type = Gauge32
_CaclIntervalInValidRMCells_Object = MibTableColumn
caclIntervalInValidRMCells = _CaclIntervalInValidRMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 12),
    _CaclIntervalInValidRMCells_Type()
)
caclIntervalInValidRMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInValidRMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInValidRMCells.setDescription("The number of Valid RM cells received from the interface during 15 minute interval.")
_CaclIntervalInRcvIdleCells_Type = Gauge32
_CaclIntervalInRcvIdleCells_Object = MibTableColumn
caclIntervalInRcvIdleCells = _CaclIntervalInRcvIdleCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 13),
    _CaclIntervalInRcvIdleCells_Type()
)
caclIntervalInRcvIdleCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInRcvIdleCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInRcvIdleCells.setDescription("The number of idle cells received from the interface during 15 minute interval.")
_CaclIntervalInHecErrDiscCells_Type = Gauge32
_CaclIntervalInHecErrDiscCells_Object = MibTableColumn
caclIntervalInHecErrDiscCells = _CaclIntervalInHecErrDiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 14),
    _CaclIntervalInHecErrDiscCells_Type()
)
caclIntervalInHecErrDiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInHecErrDiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInHecErrDiscCells.setDescription("This object is the number of received cells which were discarded because they had HEC errors during 15 minute interval.")
_CaclIntervalInHecErrCorrCells_Type = Gauge32
_CaclIntervalInHecErrCorrCells_Object = MibTableColumn
caclIntervalInHecErrCorrCells = _CaclIntervalInHecErrCorrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 15),
    _CaclIntervalInHecErrCorrCells_Type()
)
caclIntervalInHecErrCorrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInHecErrCorrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInHecErrCorrCells.setDescription("The number of received cells which had HEC errors that were corrected during 15 minute interval.")
_CaclIntervalInUpcCLP0DiscCells_Type = Gauge32
_CaclIntervalInUpcCLP0DiscCells_Object = MibTableColumn
caclIntervalInUpcCLP0DiscCells = _CaclIntervalInUpcCLP0DiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 16),
    _CaclIntervalInUpcCLP0DiscCells_Type()
)
caclIntervalInUpcCLP0DiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInUpcCLP0DiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInUpcCLP0DiscCells.setDescription("This is the counter associated with the number of CLP0 cells discarded due to policing during 15 minute interval.")
_CaclIntervalInUpcTotalDiscCells_Type = Gauge32
_CaclIntervalInUpcTotalDiscCells_Object = MibTableColumn
caclIntervalInUpcTotalDiscCells = _CaclIntervalInUpcTotalDiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 17),
    _CaclIntervalInUpcTotalDiscCells_Type()
)
caclIntervalInUpcTotalDiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInUpcTotalDiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInUpcTotalDiscCells.setDescription("The total number of cells(CLP0+1) discarded due to policing during 15 minute interval.")
_CaclIntervalInUpcTotNonCmpCells_Type = Gauge32
_CaclIntervalInUpcTotNonCmpCells_Object = MibTableColumn
caclIntervalInUpcTotNonCmpCells = _CaclIntervalInUpcTotNonCmpCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 18),
    _CaclIntervalInUpcTotNonCmpCells_Type()
)
caclIntervalInUpcTotNonCmpCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalInUpcTotNonCmpCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalInUpcTotNonCmpCells.setDescription("The number of non-compliant cells (cells that are not compliant to a specific traffic profile) discarded due to policing during 15 minute interval.")
_CaclIntervalOutXmtCLP0Cells_Type = Gauge32
_CaclIntervalOutXmtCLP0Cells_Object = MibTableColumn
caclIntervalOutXmtCLP0Cells = _CaclIntervalOutXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 19),
    _CaclIntervalOutXmtCLP0Cells_Type()
)
caclIntervalOutXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutXmtCLP0Cells.setDescription("The number of CLP0 cells transmitted to interface during 15 minute interval.")
_CaclIntervalOutXmtCLP1Cells_Type = Gauge32
_CaclIntervalOutXmtCLP1Cells_Object = MibTableColumn
caclIntervalOutXmtCLP1Cells = _CaclIntervalOutXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 20),
    _CaclIntervalOutXmtCLP1Cells_Type()
)
caclIntervalOutXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutXmtCLP1Cells.setDescription("The number of CLP1 cells transmitted to interface during 15 minute interval.")
_CaclIntervalOutValidOAMCells_Type = Gauge32
_CaclIntervalOutValidOAMCells_Object = MibTableColumn
caclIntervalOutValidOAMCells = _CaclIntervalOutValidOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 21),
    _CaclIntervalOutValidOAMCells_Type()
)
caclIntervalOutValidOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutValidOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutValidOAMCells.setDescription("The number of Operartion and Maintainance(OAM) cells received by the interface from the switch fabric during 15 minute interval.")
_CaclIntervalOutErrOAMCells_Type = Gauge32
_CaclIntervalOutErrOAMCells_Object = MibTableColumn
caclIntervalOutErrOAMCells = _CaclIntervalOutErrOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 22),
    _CaclIntervalOutErrOAMCells_Type()
)
caclIntervalOutErrOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutErrOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutErrOAMCells.setDescription("The number of errored OAM cells received by the interface from the switch fabric during 15 minute interval.")
_CaclIntervalOutVpiVciErrCells_Type = Gauge32
_CaclIntervalOutVpiVciErrCells_Object = MibTableColumn
caclIntervalOutVpiVciErrCells = _CaclIntervalOutVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 23),
    _CaclIntervalOutVpiVciErrCells_Type()
)
caclIntervalOutVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutVpiVciErrCells.setDescription("The number of cells with unknown vpi vci value in received by the interface from the switch fabric during 15 minute interval.")
_CaclIntervalOutRcvCLP0Cells_Type = Gauge32
_CaclIntervalOutRcvCLP0Cells_Object = MibTableColumn
caclIntervalOutRcvCLP0Cells = _CaclIntervalOutRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 24),
    _CaclIntervalOutRcvCLP0Cells_Type()
)
caclIntervalOutRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutRcvCLP0Cells.setDescription("The number of CLP0 cells received by the interface from the switch fabric during 15 minute interval.")
_CaclIntervalOutRcvCLP1Cells_Type = Gauge32
_CaclIntervalOutRcvCLP1Cells_Object = MibTableColumn
caclIntervalOutRcvCLP1Cells = _CaclIntervalOutRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 25),
    _CaclIntervalOutRcvCLP1Cells_Type()
)
caclIntervalOutRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutRcvCLP1Cells.setDescription("The number of CLP1 cells received by the interface from the switch fabric during 15 minute interval.")
_CaclIntervalOutRcvValidRMCells_Type = Gauge32
_CaclIntervalOutRcvValidRMCells_Object = MibTableColumn
caclIntervalOutRcvValidRMCells = _CaclIntervalOutRcvValidRMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 26),
    _CaclIntervalOutRcvValidRMCells_Type()
)
caclIntervalOutRcvValidRMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutRcvValidRMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutRcvValidRMCells.setDescription("The number of Valid RM cells received by the interface from the switch fabric during 15 minute interval.")
_CaclIntervalOutRcvIdleCells_Type = Gauge32
_CaclIntervalOutRcvIdleCells_Object = MibTableColumn
caclIntervalOutRcvIdleCells = _CaclIntervalOutRcvIdleCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 27),
    _CaclIntervalOutRcvIdleCells_Type()
)
caclIntervalOutRcvIdleCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclIntervalOutRcvIdleCells.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalOutRcvIdleCells.setDescription("The number of idle cells received by the interface from the switch fabric during 15 minute interval.")
_CaclHighIntervalInRcvCLP0Cells_Type = Gauge32
_CaclHighIntervalInRcvCLP0Cells_Object = MibTableColumn
caclHighIntervalInRcvCLP0Cells = _CaclHighIntervalInRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 28),
    _CaclHighIntervalInRcvCLP0Cells_Type()
)
caclHighIntervalInRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalInRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalInRcvCLP0Cells.setDescription("The Upper 32 bit of the number of cells received on the interface with CLP0 bit set during 15 minute interval.")
_CaclHighIntervalInRcvCLP1Cells_Type = Gauge32
_CaclHighIntervalInRcvCLP1Cells_Object = MibTableColumn
caclHighIntervalInRcvCLP1Cells = _CaclHighIntervalInRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 29),
    _CaclHighIntervalInRcvCLP1Cells_Type()
)
caclHighIntervalInRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalInRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalInRcvCLP1Cells.setDescription("The Upper 32 bit of the number of cells received on the interface with CLP1 bit set during 15 minute interval.")
_CaclHighIntervalInVpiVciErrCells_Type = Gauge32
_CaclHighIntervalInVpiVciErrCells_Object = MibTableColumn
caclHighIntervalInVpiVciErrCells = _CaclHighIntervalInVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 30),
    _CaclHighIntervalInVpiVciErrCells_Type()
)
caclHighIntervalInVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalInVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalInVpiVciErrCells.setDescription("The Upper 32 bit of the number of cells received from the interface with unknown Vpi/Vci values during 15 minute interval.")
_CaclHighIntervalInXmtCLP0Cells_Type = Gauge32
_CaclHighIntervalInXmtCLP0Cells_Object = MibTableColumn
caclHighIntervalInXmtCLP0Cells = _CaclHighIntervalInXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 31),
    _CaclHighIntervalInXmtCLP0Cells_Type()
)
caclHighIntervalInXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalInXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalInXmtCLP0Cells.setDescription("The Upper 32 bit of the number of CLP0 cells received from the interface and transmitted to the switch fabric during 15 minute interval.")
_CaclHighIntervalInXmtCLP1Cells_Type = Gauge32
_CaclHighIntervalInXmtCLP1Cells_Object = MibTableColumn
caclHighIntervalInXmtCLP1Cells = _CaclHighIntervalInXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 32),
    _CaclHighIntervalInXmtCLP1Cells_Type()
)
caclHighIntervalInXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalInXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalInXmtCLP1Cells.setDescription("The Upper 32 bit of the number of CLP1 cells received from the interface and transmitted to the switch fabric during 15 minute interval.")
_CaclHighIntervalInHecErrDiscCells_Type = Gauge32
_CaclHighIntervalInHecErrDiscCells_Object = MibTableColumn
caclHighIntervalInHecErrDiscCells = _CaclHighIntervalInHecErrDiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 33),
    _CaclHighIntervalInHecErrDiscCells_Type()
)
caclHighIntervalInHecErrDiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalInHecErrDiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalInHecErrDiscCells.setDescription("This object is the Upper 32 bit of the number of received cells which were discarded because they had HEC errors during 15 minute interval.")
_CaclHighIntervalInHecErrCorrCells_Type = Gauge32
_CaclHighIntervalInHecErrCorrCells_Object = MibTableColumn
caclHighIntervalInHecErrCorrCells = _CaclHighIntervalInHecErrCorrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 34),
    _CaclHighIntervalInHecErrCorrCells_Type()
)
caclHighIntervalInHecErrCorrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalInHecErrCorrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalInHecErrCorrCells.setDescription("The number of received cells which had HEC errors that were corrected during 15 minute interval.")
_CaclHighIntervalOutXmtCLP0Cells_Type = Gauge32
_CaclHighIntervalOutXmtCLP0Cells_Object = MibTableColumn
caclHighIntervalOutXmtCLP0Cells = _CaclHighIntervalOutXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 35),
    _CaclHighIntervalOutXmtCLP0Cells_Type()
)
caclHighIntervalOutXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalOutXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalOutXmtCLP0Cells.setDescription("The number of CLP0 cells transmitted to interface during 15 minute interval.")
_CaclHighIntervalOutXmtCLP1Cells_Type = Gauge32
_CaclHighIntervalOutXmtCLP1Cells_Object = MibTableColumn
caclHighIntervalOutXmtCLP1Cells = _CaclHighIntervalOutXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 36),
    _CaclHighIntervalOutXmtCLP1Cells_Type()
)
caclHighIntervalOutXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalOutXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalOutXmtCLP1Cells.setDescription("The number of CLP1 cells transmitted to interface during 15 minute interval.")
_CaclHighIntervalOutVpiVciErrCells_Type = Gauge32
_CaclHighIntervalOutVpiVciErrCells_Object = MibTableColumn
caclHighIntervalOutVpiVciErrCells = _CaclHighIntervalOutVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 37),
    _CaclHighIntervalOutVpiVciErrCells_Type()
)
caclHighIntervalOutVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalOutVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalOutVpiVciErrCells.setDescription("The number of cells with unknown vpi vci value in received by the interface from the switch fabric during 15 minute interval.")
_CaclHighIntervalOutRcvCLP0Cells_Type = Gauge32
_CaclHighIntervalOutRcvCLP0Cells_Object = MibTableColumn
caclHighIntervalOutRcvCLP0Cells = _CaclHighIntervalOutRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 38),
    _CaclHighIntervalOutRcvCLP0Cells_Type()
)
caclHighIntervalOutRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalOutRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalOutRcvCLP0Cells.setDescription("The number of CLP0 cells received by the interface from the switch fabric during 15 minute interval.")
_CaclHighIntervalOutRcvCLP1Cells_Type = Gauge32
_CaclHighIntervalOutRcvCLP1Cells_Object = MibTableColumn
caclHighIntervalOutRcvCLP1Cells = _CaclHighIntervalOutRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 2, 1, 39),
    _CaclHighIntervalOutRcvCLP1Cells_Type()
)
caclHighIntervalOutRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHighIntervalOutRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHighIntervalOutRcvCLP1Cells.setDescription("The number of CLP1 cells received by the interface from the switch fabric during 15 minute interval.")
_CaclXStatsTable_Object = MibTable
caclXStatsTable = _CaclXStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3)
)
if mibBuilder.loadTexts:
    caclXStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caclXStatsTable.setDescription("The ATM Cell layer stats table is for the cell layer over a physical line. There is an entry for each SONET, DS3 or DS1 line. The table maintains objects that apply to ATM end-systems, as well as objects that apply only to ATM switches. In all the following descriptions of objects, CLP-0 means Cell Loss Priority = 0, and CLP-1 means Cell Loss Priority = 1. ATM cells with CLP=0 have a higher priority in regard to cell loss than ATM cells with CLP=1. Therefore, during resource congestions, CLP=1 cells are dropped before any CLP=0 cell is dropped. Ingress direction means coming from network to the switch. Egress direction means going from switch to the network.")
_CaclXStatsEntry_Object = MibTableRow
caclXStatsEntry = _CaclXStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    caclXStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caclXStatsEntry.setDescription("An entry for the ATM Cell layer statistics for a physical line. These are realtime statistics which are collected per cell layer over a physical line. Entries are created automatically for each line. The table is indexed by the ifIndex value of the atm(37) interface.")
_CaclHCInValidOAMCells_Type = Counter64
_CaclHCInValidOAMCells_Object = MibTableColumn
caclHCInValidOAMCells = _CaclHCInValidOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 1),
    _CaclHCInValidOAMCells_Type()
)
caclHCInValidOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCInValidOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCInValidOAMCells.setDescription("The 64 bit version of the number of valid Operation and Maintainance(OAM) cells received on the interface.")
_CaclHCInVpiVciErrCells_Type = Counter64
_CaclHCInVpiVciErrCells_Object = MibTableColumn
caclHCInVpiVciErrCells = _CaclHCInVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 2),
    _CaclHCInVpiVciErrCells_Type()
)
caclHCInVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCInVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCInVpiVciErrCells.setDescription("The 64 bit version of the number of cells received from the interface with unknown Vpi/Vci values.")
_CaclHCInXmtCLP0Cells_Type = Counter64
_CaclHCInXmtCLP0Cells_Object = MibTableColumn
caclHCInXmtCLP0Cells = _CaclHCInXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 3),
    _CaclHCInXmtCLP0Cells_Type()
)
caclHCInXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCInXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCInXmtCLP0Cells.setDescription("The 64 bit version of the number of CLP0 cells received from the interface and transmitted to the switch fabric.")
_CaclHCInXmtCLP1Cells_Type = Counter64
_CaclHCInXmtCLP1Cells_Object = MibTableColumn
caclHCInXmtCLP1Cells = _CaclHCInXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 4),
    _CaclHCInXmtCLP1Cells_Type()
)
caclHCInXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCInXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCInXmtCLP1Cells.setDescription("The 64 bit version of the number of CLP1 cells received from the interface and transmitted to the switch fabric.")
_CaclHCInHecErrDiscCells_Type = Counter64
_CaclHCInHecErrDiscCells_Object = MibTableColumn
caclHCInHecErrDiscCells = _CaclHCInHecErrDiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 5),
    _CaclHCInHecErrDiscCells_Type()
)
caclHCInHecErrDiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCInHecErrDiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCInHecErrDiscCells.setDescription("Header Error Check (HEC) calculation is used to provide error detection and correction from the ATM cell header. This object is 64 bit version of the the number of received cells which were discarded because they had HEC errors.")
_CaclHCInHecErrCorrectedCells_Type = Counter64
_CaclHCInHecErrCorrectedCells_Object = MibTableColumn
caclHCInHecErrCorrectedCells = _CaclHCInHecErrCorrectedCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 6),
    _CaclHCInHecErrCorrectedCells_Type()
)
caclHCInHecErrCorrectedCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCInHecErrCorrectedCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCInHecErrCorrectedCells.setDescription("The 64 bit version of thenumber of received cells which had HEC errors that were corrected.")
_CaclHCOutValidOAMCells_Type = Counter64
_CaclHCOutValidOAMCells_Object = MibTableColumn
caclHCOutValidOAMCells = _CaclHCOutValidOAMCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 7),
    _CaclHCOutValidOAMCells_Type()
)
caclHCOutValidOAMCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCOutValidOAMCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCOutValidOAMCells.setDescription("The 64 bit version of the number of Operartion and Maintainance(OAM) cells received by the interface from the switch fabric.")
_CaclHCOutRcvCLP0Cells_Type = Counter64
_CaclHCOutRcvCLP0Cells_Object = MibTableColumn
caclHCOutRcvCLP0Cells = _CaclHCOutRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 8),
    _CaclHCOutRcvCLP0Cells_Type()
)
caclHCOutRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCOutRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCOutRcvCLP0Cells.setDescription("The 64 bit version of the number of CLP0 cells received by the interface from the switch fabric.")
_CaclHCOutRcvCLP1Cells_Type = Counter64
_CaclHCOutRcvCLP1Cells_Object = MibTableColumn
caclHCOutRcvCLP1Cells = _CaclHCOutRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 3, 1, 9),
    _CaclHCOutRcvCLP1Cells_Type()
)
caclHCOutRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCOutRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCOutRcvCLP1Cells.setDescription("The 64 bit version of the number of CLP1 cells received by the interface from the switch fabric.")
_CaclXIntervalStatsTable_Object = MibTable
caclXIntervalStatsTable = _CaclXIntervalStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4)
)
if mibBuilder.loadTexts:
    caclXIntervalStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    caclXIntervalStatsTable.setDescription("The ATM Cell layer interval stats table. This table contains statistics for the current (incomplete) interval and upto 96 previous (completed) 15-minute intervals.")
_CaclXIntervalStatsEntry_Object = MibTableRow
caclXIntervalStatsEntry = _CaclXIntervalStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1)
)
caclXIntervalStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-ATM-CELL-LAYER-MIB", "caclIntervalNumber"),
)
if mibBuilder.loadTexts:
    caclXIntervalStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    caclXIntervalStatsEntry.setDescription("An entry for the ATM Cell layer interval statistics for a physical line. Entries are created automatically for each line. The table is indexed by the ifIndex and interval number. Interval number 0 is the current interval being collected.")
_CaclHCIntervalInRcvCLP0Cells_Type = Counter64
_CaclHCIntervalInRcvCLP0Cells_Object = MibTableColumn
caclHCIntervalInRcvCLP0Cells = _CaclHCIntervalInRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 1),
    _CaclHCIntervalInRcvCLP0Cells_Type()
)
caclHCIntervalInRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalInRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalInRcvCLP0Cells.setDescription("The 64 bit version of the number of cells received on the interface with CLP0 bit set during 15 minute interval.")
_CaclHCIntervalInRcvCLP1Cells_Type = Counter64
_CaclHCIntervalInRcvCLP1Cells_Object = MibTableColumn
caclHCIntervalInRcvCLP1Cells = _CaclHCIntervalInRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 2),
    _CaclHCIntervalInRcvCLP1Cells_Type()
)
caclHCIntervalInRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalInRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalInRcvCLP1Cells.setDescription("The 64 bit version of the number of cells received on the interface with CLP1 bit set during 15 minute interval.")
_CaclHCIntervalInVpiVciErrCells_Type = Counter64
_CaclHCIntervalInVpiVciErrCells_Object = MibTableColumn
caclHCIntervalInVpiVciErrCells = _CaclHCIntervalInVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 3),
    _CaclHCIntervalInVpiVciErrCells_Type()
)
caclHCIntervalInVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalInVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalInVpiVciErrCells.setDescription("The 64 bit version of the number of cells received from the interface with unknown Vpi/Vci values during 15 minute interval.")
_CaclHCIntervalInXmtCLP0Cells_Type = Counter64
_CaclHCIntervalInXmtCLP0Cells_Object = MibTableColumn
caclHCIntervalInXmtCLP0Cells = _CaclHCIntervalInXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 4),
    _CaclHCIntervalInXmtCLP0Cells_Type()
)
caclHCIntervalInXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalInXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalInXmtCLP0Cells.setDescription("The 64 bit version of the number of CLP0 cells received from the interface and transmitted to the switch fabric during 15 minute interval.")
_CaclHCIntervalInXmtCLP1Cells_Type = Counter64
_CaclHCIntervalInXmtCLP1Cells_Object = MibTableColumn
caclHCIntervalInXmtCLP1Cells = _CaclHCIntervalInXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 5),
    _CaclHCIntervalInXmtCLP1Cells_Type()
)
caclHCIntervalInXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalInXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalInXmtCLP1Cells.setDescription("The 64 bit version of the number of CLP1 cells received from the interface and transmitted to the switch fabric during 15 minute interval.")
_CaclHCIntervalInHecErrDiscCells_Type = Counter64
_CaclHCIntervalInHecErrDiscCells_Object = MibTableColumn
caclHCIntervalInHecErrDiscCells = _CaclHCIntervalInHecErrDiscCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 6),
    _CaclHCIntervalInHecErrDiscCells_Type()
)
caclHCIntervalInHecErrDiscCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalInHecErrDiscCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalInHecErrDiscCells.setDescription("This object is the 64 bit version of the number of received cells which were discarded because they had HEC errors during 15 minute interval.")
_CaclHCIntervalInHecErrCorrCells_Type = Counter64
_CaclHCIntervalInHecErrCorrCells_Object = MibTableColumn
caclHCIntervalInHecErrCorrCells = _CaclHCIntervalInHecErrCorrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 7),
    _CaclHCIntervalInHecErrCorrCells_Type()
)
caclHCIntervalInHecErrCorrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalInHecErrCorrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalInHecErrCorrCells.setDescription("The 64 bit version of the number of received cells which had HEC errors that were corrected during 15 minute interval.")
_CaclHCIntervalOutXmtCLP0Cells_Type = Counter64
_CaclHCIntervalOutXmtCLP0Cells_Object = MibTableColumn
caclHCIntervalOutXmtCLP0Cells = _CaclHCIntervalOutXmtCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 8),
    _CaclHCIntervalOutXmtCLP0Cells_Type()
)
caclHCIntervalOutXmtCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalOutXmtCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalOutXmtCLP0Cells.setDescription("The 64 bit version of the number of CLP0 cells transmitted to interface during 15 minute interval.")
_CaclHCIntervalOutXmtCLP1Cells_Type = Counter64
_CaclHCIntervalOutXmtCLP1Cells_Object = MibTableColumn
caclHCIntervalOutXmtCLP1Cells = _CaclHCIntervalOutXmtCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 9),
    _CaclHCIntervalOutXmtCLP1Cells_Type()
)
caclHCIntervalOutXmtCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalOutXmtCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalOutXmtCLP1Cells.setDescription("The 64 bit version of the number of CLP1 cells transmitted to interface during 15 minute interval.")
_CaclHCIntervalOutVpiVciErrCells_Type = Counter64
_CaclHCIntervalOutVpiVciErrCells_Object = MibTableColumn
caclHCIntervalOutVpiVciErrCells = _CaclHCIntervalOutVpiVciErrCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 10),
    _CaclHCIntervalOutVpiVciErrCells_Type()
)
caclHCIntervalOutVpiVciErrCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalOutVpiVciErrCells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalOutVpiVciErrCells.setDescription("The 64 bit version of the number of cells with unknown vpi vci value in received by the interface from the switch fabric during 15 minute interval.")
_CaclHCIntervalOutRcvCLP0Cells_Type = Counter64
_CaclHCIntervalOutRcvCLP0Cells_Object = MibTableColumn
caclHCIntervalOutRcvCLP0Cells = _CaclHCIntervalOutRcvCLP0Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 11),
    _CaclHCIntervalOutRcvCLP0Cells_Type()
)
caclHCIntervalOutRcvCLP0Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalOutRcvCLP0Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalOutRcvCLP0Cells.setDescription("The 64 bit version of the number of CLP0 cells received by the interfacefrom the switch fabric during 15 minute interval.")
_CaclHCIntervalOutRcvCLP1Cells_Type = Counter64
_CaclHCIntervalOutRcvCLP1Cells_Object = MibTableColumn
caclHCIntervalOutRcvCLP1Cells = _CaclHCIntervalOutRcvCLP1Cells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 2, 4, 1, 12),
    _CaclHCIntervalOutRcvCLP1Cells_Type()
)
caclHCIntervalOutRcvCLP1Cells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    caclHCIntervalOutRcvCLP1Cells.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalOutRcvCLP1Cells.setDescription("The 64 bit version of the number of CLP1 cells received by the interface from the switch fabric during 15 minute interval.")
_CaclMIBConformance_ObjectIdentity = ObjectIdentity
caclMIBConformance = _CaclMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3)
)
_CaclMIBCompliances_ObjectIdentity = ObjectIdentity
caclMIBCompliances = _CaclMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 1)
)
_CaclMIBGroups_ObjectIdentity = ObjectIdentity
caclMIBGroups = _CaclMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2)
)
caclStatsEntry.registerAugmentions(
    ("CISCO-ATM-CELL-LAYER-MIB",
     "caclXStatsEntry")
)
caclXStatsEntry.setIndexNames(*caclStatsEntry.getIndexNames())

# Managed Objects groups

caclMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 1)
)
caclMIBGroup.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclNullCellHeader"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclNullCellPayload"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHecCosetEnable"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclPayloadScramblingEnable"))
)
if mibBuilder.loadTexts:
    caclMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    caclMIBGroup.setDescription("A collection of objects which provide ATM cell layer configuration parmeters.")

caclATMSwitchStatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 2)
)
caclATMSwitchStatsMIBGroup.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInGfcCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInLastUnknVpi"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInLastUnknVci"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvIdleCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInHecErrCorrectedCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcCLP0DiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcTotalDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcTotalNonCompCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutRcvValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutRcvIdleCells"))
)
if mibBuilder.loadTexts:
    caclATMSwitchStatsMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caclATMSwitchStatsMIBGroup.setDescription("A collection of objects which provide statistics for ATM switch interfaces.")

caclATMEndSyatemStatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 3)
)
caclATMEndSyatemStatsMIBGroup.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInGfcCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInLastUnknVpi"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInLastUnknVci"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvIdleCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInHecErrCorrectedCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcCLP0DiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcTotalDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcTotalNonCompCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutVpiVciErrCells"))
)
if mibBuilder.loadTexts:
    caclATMEndSyatemStatsMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caclATMEndSyatemStatsMIBGroup.setDescription("A collection of objects which provide statistics for ATM end-system interfaces.")

caclHighSpeedATMMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 4)
)
caclHighSpeedATMMIBGroup.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclHInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHOutXmtCLP1Cells"))
)
if mibBuilder.loadTexts:
    caclHighSpeedATMMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caclHighSpeedATMMIBGroup.setDescription("These statistics apply to ATM interfaces with speed of OC12 or higher.")

caclIntervalStatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 5)
)
caclIntervalStatsMIBGroup.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclTimeElapsed"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclValidIntervals"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInvalidIntervals"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInGfcCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInLastUnknVpi"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInLastUnknVci"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInRcvIdleCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInHecErrCorrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInUpcCLP0DiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInUpcTotalDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInUpcTotNonCmpCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutRcvValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutRcvIdleCells"))
)
if mibBuilder.loadTexts:
    caclIntervalStatsMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    caclIntervalStatsMIBGroup.setDescription("A collection of interval statistics.")

caclATMSwitchStatsMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 6)
)
caclATMSwitchStatsMIBGroup1.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclInXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutRcvValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutRcvIdleCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighInXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighInXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighOutRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighOutRcvCLP1Cells"))
)
if mibBuilder.loadTexts:
    caclATMSwitchStatsMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    caclATMSwitchStatsMIBGroup1.setDescription("A collection of objects which provide statistics for ATM switch interfaces.")

caclATMStatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 7)
)
caclATMStatsMIBGroup.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInGfcCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInLastUnknVpi"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInLastUnknVci"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInRcvIdleCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInHecErrCorrectedCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcCLP0DiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcTotalDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInUpcTotalNonCompCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclOutVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighInValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighInHecErrCorrectedCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighOutValidOAMCells"))
)
if mibBuilder.loadTexts:
    caclATMStatsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    caclATMStatsMIBGroup.setDescription("A collection of objects which provide statistics for ATM switch and ATM end-system interfaces.")

caclHighSpeedATMMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 8)
)
caclHighSpeedATMMIBGroup1.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclHInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCInValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCInXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCInXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCInHecErrCorrectedCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCOutValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCOutRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCOutRcvCLP1Cells"))
)
if mibBuilder.loadTexts:
    caclHighSpeedATMMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    caclHighSpeedATMMIBGroup1.setDescription("These statistics apply to ATM interfaces with speed of OC12 or higher.")

caclIntervalStatsMIBGroup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 9)
)
caclIntervalStatsMIBGroup1.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclTimeElapsed"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclValidIntervals"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclInvalidIntervals"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInGfcCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInLastUnknVpi"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInLastUnknVci"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInRcvIdleCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInHecErrCorrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInUpcCLP0DiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInUpcTotalDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalInUpcTotNonCmpCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutValidOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutErrOAMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutRcvValidRMCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalOutRcvIdleCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalInXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalInXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalInHecErrCorrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalOutVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalOutRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighIntervalOutRcvCLP1Cells"))
)
if mibBuilder.loadTexts:
    caclIntervalStatsMIBGroup1.setStatus("current")
if mibBuilder.loadTexts:
    caclIntervalStatsMIBGroup1.setDescription("A collection of interval statistics.")

caclHCIntervalStatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 2, 10)
)
caclHCIntervalStatsMIBGroup.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalInRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalInRcvCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalInVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalInXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalInXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalInHecErrDiscCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalInHecErrCorrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalOutXmtCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalOutXmtCLP1Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalOutVpiVciErrCells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalOutRcvCLP0Cells"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalOutRcvCLP1Cells"))
)
if mibBuilder.loadTexts:
    caclHCIntervalStatsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    caclHCIntervalStatsMIBGroup.setDescription("A collection of interval statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

caclMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 1, 1)
)
caclMIBCompliance.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclMIBGroup"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclATMSwitchStatsMIBGroup"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclATMEndSyatemStatsMIBGroup"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighSpeedATMMIBGroup"))
)
if mibBuilder.loadTexts:
    caclMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    caclMIBCompliance.setDescription("The Compliance statement for the Cisco ATM Cell layer MIB.")

caclMIBCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 133, 1, 3, 1, 2)
)
caclMIBCompliance1.setObjects(
      *(("CISCO-ATM-CELL-LAYER-MIB", "caclMIBGroup"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclATMSwitchStatsMIBGroup1"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclATMStatsMIBGroup"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHighSpeedATMMIBGroup1"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclIntervalStatsMIBGroup1"),
        ("CISCO-ATM-CELL-LAYER-MIB", "caclHCIntervalStatsMIBGroup"))
)
if mibBuilder.loadTexts:
    caclMIBCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    caclMIBCompliance1.setDescription("The Compliance statement for the Cisco ATM Cell layer MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-CELL-LAYER-MIB",
    **{"ciscoAtmCellLayerMIB": ciscoAtmCellLayerMIB,
       "ciscoAtmCellLayerMIBObjects": ciscoAtmCellLayerMIBObjects,
       "caclConfig": caclConfig,
       "caclConfigTable": caclConfigTable,
       "caclConfigEntry": caclConfigEntry,
       "caclNullCellHeader": caclNullCellHeader,
       "caclNullCellPayload": caclNullCellPayload,
       "caclHecCosetEnable": caclHecCosetEnable,
       "caclPayloadScramblingEnable": caclPayloadScramblingEnable,
       "caclTimeElapsed": caclTimeElapsed,
       "caclValidIntervals": caclValidIntervals,
       "caclInvalidIntervals": caclInvalidIntervals,
       "caclStats": caclStats,
       "caclStatsTable": caclStatsTable,
       "caclStatsEntry": caclStatsEntry,
       "caclInRcvCLP0Cells": caclInRcvCLP0Cells,
       "caclInRcvCLP1Cells": caclInRcvCLP1Cells,
       "caclInValidOAMCells": caclInValidOAMCells,
       "caclInErrOAMCells": caclInErrOAMCells,
       "caclInGfcCells": caclInGfcCells,
       "caclInVpiVciErrCells": caclInVpiVciErrCells,
       "caclInLastUnknVpi": caclInLastUnknVpi,
       "caclInLastUnknVci": caclInLastUnknVci,
       "caclInXmtCLP0Cells": caclInXmtCLP0Cells,
       "caclInXmtCLP1Cells": caclInXmtCLP1Cells,
       "caclInValidRMCells": caclInValidRMCells,
       "caclInRcvIdleCells": caclInRcvIdleCells,
       "caclInHecErrDiscCells": caclInHecErrDiscCells,
       "caclInHecErrCorrectedCells": caclInHecErrCorrectedCells,
       "caclInUpcCLP0DiscCells": caclInUpcCLP0DiscCells,
       "caclInUpcTotalDiscCells": caclInUpcTotalDiscCells,
       "caclInUpcTotalNonCompCells": caclInUpcTotalNonCompCells,
       "caclOutXmtCLP0Cells": caclOutXmtCLP0Cells,
       "caclOutXmtCLP1Cells": caclOutXmtCLP1Cells,
       "caclOutValidOAMCells": caclOutValidOAMCells,
       "caclOutErrOAMCells": caclOutErrOAMCells,
       "caclOutVpiVciErrCells": caclOutVpiVciErrCells,
       "caclOutRcvCLP0Cells": caclOutRcvCLP0Cells,
       "caclOutRcvCLP1Cells": caclOutRcvCLP1Cells,
       "caclOutRcvValidRMCells": caclOutRcvValidRMCells,
       "caclOutRcvIdleCells": caclOutRcvIdleCells,
       "caclHInRcvCLP0Cells": caclHInRcvCLP0Cells,
       "caclHInRcvCLP1Cells": caclHInRcvCLP1Cells,
       "caclHOutXmtCLP0Cells": caclHOutXmtCLP0Cells,
       "caclHOutXmtCLP1Cells": caclHOutXmtCLP1Cells,
       "caclHighInRcvCLP0Cells": caclHighInRcvCLP0Cells,
       "caclHighInRcvCLP1Cells": caclHighInRcvCLP1Cells,
       "caclHighInValidOAMCells": caclHighInValidOAMCells,
       "caclHighInVpiVciErrCells": caclHighInVpiVciErrCells,
       "caclHighInXmtCLP0Cells": caclHighInXmtCLP0Cells,
       "caclHighInXmtCLP1Cells": caclHighInXmtCLP1Cells,
       "caclHighInHecErrDiscCells": caclHighInHecErrDiscCells,
       "caclHighInHecErrCorrectedCells": caclHighInHecErrCorrectedCells,
       "caclHighOutXmtCLP0Cells": caclHighOutXmtCLP0Cells,
       "caclHighOutXmtCLP1Cells": caclHighOutXmtCLP1Cells,
       "caclHighOutValidOAMCells": caclHighOutValidOAMCells,
       "caclHighOutRcvCLP0Cells": caclHighOutRcvCLP0Cells,
       "caclHighOutRcvCLP1Cells": caclHighOutRcvCLP1Cells,
       "caclIntervalStatsTable": caclIntervalStatsTable,
       "caclIntervalStatsEntry": caclIntervalStatsEntry,
       "caclIntervalNumber": caclIntervalNumber,
       "caclIntervalInRcvCLP0Cells": caclIntervalInRcvCLP0Cells,
       "caclIntervalInRcvCLP1Cells": caclIntervalInRcvCLP1Cells,
       "caclIntervalInValidOAMCells": caclIntervalInValidOAMCells,
       "caclIntervalInErrOAMCells": caclIntervalInErrOAMCells,
       "caclIntervalInGfcCells": caclIntervalInGfcCells,
       "caclIntervalInVpiVciErrCells": caclIntervalInVpiVciErrCells,
       "caclIntervalInLastUnknVpi": caclIntervalInLastUnknVpi,
       "caclIntervalInLastUnknVci": caclIntervalInLastUnknVci,
       "caclIntervalInXmtCLP0Cells": caclIntervalInXmtCLP0Cells,
       "caclIntervalInXmtCLP1Cells": caclIntervalInXmtCLP1Cells,
       "caclIntervalInValidRMCells": caclIntervalInValidRMCells,
       "caclIntervalInRcvIdleCells": caclIntervalInRcvIdleCells,
       "caclIntervalInHecErrDiscCells": caclIntervalInHecErrDiscCells,
       "caclIntervalInHecErrCorrCells": caclIntervalInHecErrCorrCells,
       "caclIntervalInUpcCLP0DiscCells": caclIntervalInUpcCLP0DiscCells,
       "caclIntervalInUpcTotalDiscCells": caclIntervalInUpcTotalDiscCells,
       "caclIntervalInUpcTotNonCmpCells": caclIntervalInUpcTotNonCmpCells,
       "caclIntervalOutXmtCLP0Cells": caclIntervalOutXmtCLP0Cells,
       "caclIntervalOutXmtCLP1Cells": caclIntervalOutXmtCLP1Cells,
       "caclIntervalOutValidOAMCells": caclIntervalOutValidOAMCells,
       "caclIntervalOutErrOAMCells": caclIntervalOutErrOAMCells,
       "caclIntervalOutVpiVciErrCells": caclIntervalOutVpiVciErrCells,
       "caclIntervalOutRcvCLP0Cells": caclIntervalOutRcvCLP0Cells,
       "caclIntervalOutRcvCLP1Cells": caclIntervalOutRcvCLP1Cells,
       "caclIntervalOutRcvValidRMCells": caclIntervalOutRcvValidRMCells,
       "caclIntervalOutRcvIdleCells": caclIntervalOutRcvIdleCells,
       "caclHighIntervalInRcvCLP0Cells": caclHighIntervalInRcvCLP0Cells,
       "caclHighIntervalInRcvCLP1Cells": caclHighIntervalInRcvCLP1Cells,
       "caclHighIntervalInVpiVciErrCells": caclHighIntervalInVpiVciErrCells,
       "caclHighIntervalInXmtCLP0Cells": caclHighIntervalInXmtCLP0Cells,
       "caclHighIntervalInXmtCLP1Cells": caclHighIntervalInXmtCLP1Cells,
       "caclHighIntervalInHecErrDiscCells": caclHighIntervalInHecErrDiscCells,
       "caclHighIntervalInHecErrCorrCells": caclHighIntervalInHecErrCorrCells,
       "caclHighIntervalOutXmtCLP0Cells": caclHighIntervalOutXmtCLP0Cells,
       "caclHighIntervalOutXmtCLP1Cells": caclHighIntervalOutXmtCLP1Cells,
       "caclHighIntervalOutVpiVciErrCells": caclHighIntervalOutVpiVciErrCells,
       "caclHighIntervalOutRcvCLP0Cells": caclHighIntervalOutRcvCLP0Cells,
       "caclHighIntervalOutRcvCLP1Cells": caclHighIntervalOutRcvCLP1Cells,
       "caclXStatsTable": caclXStatsTable,
       "caclXStatsEntry": caclXStatsEntry,
       "caclHCInValidOAMCells": caclHCInValidOAMCells,
       "caclHCInVpiVciErrCells": caclHCInVpiVciErrCells,
       "caclHCInXmtCLP0Cells": caclHCInXmtCLP0Cells,
       "caclHCInXmtCLP1Cells": caclHCInXmtCLP1Cells,
       "caclHCInHecErrDiscCells": caclHCInHecErrDiscCells,
       "caclHCInHecErrCorrectedCells": caclHCInHecErrCorrectedCells,
       "caclHCOutValidOAMCells": caclHCOutValidOAMCells,
       "caclHCOutRcvCLP0Cells": caclHCOutRcvCLP0Cells,
       "caclHCOutRcvCLP1Cells": caclHCOutRcvCLP1Cells,
       "caclXIntervalStatsTable": caclXIntervalStatsTable,
       "caclXIntervalStatsEntry": caclXIntervalStatsEntry,
       "caclHCIntervalInRcvCLP0Cells": caclHCIntervalInRcvCLP0Cells,
       "caclHCIntervalInRcvCLP1Cells": caclHCIntervalInRcvCLP1Cells,
       "caclHCIntervalInVpiVciErrCells": caclHCIntervalInVpiVciErrCells,
       "caclHCIntervalInXmtCLP0Cells": caclHCIntervalInXmtCLP0Cells,
       "caclHCIntervalInXmtCLP1Cells": caclHCIntervalInXmtCLP1Cells,
       "caclHCIntervalInHecErrDiscCells": caclHCIntervalInHecErrDiscCells,
       "caclHCIntervalInHecErrCorrCells": caclHCIntervalInHecErrCorrCells,
       "caclHCIntervalOutXmtCLP0Cells": caclHCIntervalOutXmtCLP0Cells,
       "caclHCIntervalOutXmtCLP1Cells": caclHCIntervalOutXmtCLP1Cells,
       "caclHCIntervalOutVpiVciErrCells": caclHCIntervalOutVpiVciErrCells,
       "caclHCIntervalOutRcvCLP0Cells": caclHCIntervalOutRcvCLP0Cells,
       "caclHCIntervalOutRcvCLP1Cells": caclHCIntervalOutRcvCLP1Cells,
       "caclMIBConformance": caclMIBConformance,
       "caclMIBCompliances": caclMIBCompliances,
       "caclMIBCompliance": caclMIBCompliance,
       "caclMIBCompliance1": caclMIBCompliance1,
       "caclMIBGroups": caclMIBGroups,
       "caclMIBGroup": caclMIBGroup,
       "caclATMSwitchStatsMIBGroup": caclATMSwitchStatsMIBGroup,
       "caclATMEndSyatemStatsMIBGroup": caclATMEndSyatemStatsMIBGroup,
       "caclHighSpeedATMMIBGroup": caclHighSpeedATMMIBGroup,
       "caclIntervalStatsMIBGroup": caclIntervalStatsMIBGroup,
       "caclATMSwitchStatsMIBGroup1": caclATMSwitchStatsMIBGroup1,
       "caclATMStatsMIBGroup": caclATMStatsMIBGroup,
       "caclHighSpeedATMMIBGroup1": caclHighSpeedATMMIBGroup1,
       "caclIntervalStatsMIBGroup1": caclIntervalStatsMIBGroup1,
       "caclHCIntervalStatsMIBGroup": caclHCIntervalStatsMIBGroup}
)
