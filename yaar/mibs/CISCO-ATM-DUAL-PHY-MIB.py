# SNMP MIB module (CISCO-ATM-DUAL-PHY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ATM-DUAL-PHY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:06:04 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "CISCO-TC",
    "InterfaceIndexOrZero")

(InterfaceIndex,
 ifIndex) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex",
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

ciscoAtmDualPhyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 60)
)
if mibBuilder.loadTexts:
    ciscoAtmDualPhyMIB.setLastUpdated("9608300000Z")
if mibBuilder.loadTexts:
    ciscoAtmDualPhyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAtmDualPhyMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAtmDualPhyMIB.setDescription("Initial version of this MIB module. Phy definition Throughout this document phy is used as an abbreviation for Physical Interface. In particular it refers to a physical ATM jack on a Catalyst 5000 ATM card. This card can be fitted with either one or two physical jacks, only one of which may be active at any given moment. The second phy serves as a redundant connector to the ATM backbone. Note, however, that for logistical reasons, each phy has a separate ifIndex. Support of the phy by ifTable The dual phy entity on the c5K ATM line card is managed using the ifTable. Specific interpretations of ifTable for the dual phy entity are as follows. Object Use for dual phy entity ====== ======================= ifIndex Each phy entity is represented by an ifEntry. ifDescr Description of the phy entity. ifType The value for the phy entity is other(1). ifSpeed See [1]. ifPhysAddress An octet string of zero length, per [1]. ifAdminStatus See [1]. ifOperStatus See [1]. In addition, note that a phy can be in the up state but still not be the active phy. However, the active phy will always be up. ifLastChange See [1]. ifName See [1]. ifLinkUpDownTrapEnable disabled(2). ifHighSpeed See [1]. ifConnectorPresent true(1). References [1] McCloghrie, K. and F. Kastenholz, Evolution of the Interfaces Group of MIB-II, RFC 1573, Hughes LAN Systems, FTP Software, January 1994.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAtmDualPhyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAtmDualPhyMIBObjects = _CiscoAtmDualPhyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1)
)
_CadpStatistics_ObjectIdentity = ObjectIdentity
cadpStatistics = _CadpStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1)
)
_CadpStatTable_Object = MibTable
cadpStatTable = _CadpStatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cadpStatTable.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatTable.setDescription("A table of status information about ATM phy.")
_CadpStatEntry_Object = MibTableRow
cadpStatEntry = _CadpStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1)
)
cadpStatEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cadpStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatEntry.setDescription("An Atm Phy table entry, containing information about a phy on this ATM module.")
_CadpStatLossOfSignal_Type = TruthValue
_CadpStatLossOfSignal_Object = MibTableColumn
cadpStatLossOfSignal = _CadpStatLossOfSignal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 1),
    _CadpStatLossOfSignal_Type()
)
cadpStatLossOfSignal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatLossOfSignal.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatLossOfSignal.setDescription("Set to true if the phy is currently experiencing a loss of signal (LOS) from its connected port. Set to false if the phy is not experiencing a loss of signal.")
_CadpStatFarEndReceiveFailure_Type = TruthValue
_CadpStatFarEndReceiveFailure_Object = MibTableColumn
cadpStatFarEndReceiveFailure = _CadpStatFarEndReceiveFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 2),
    _CadpStatFarEndReceiveFailure_Type()
)
cadpStatFarEndReceiveFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatFarEndReceiveFailure.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatFarEndReceiveFailure.setDescription("Set to true if the phy is currently experiencing a far end receive failure (FERF) with its connected port. Set to false if the phy is not experiencing a far end receive failure.")
_CadpStatActive_Type = TruthValue
_CadpStatActive_Object = MibTableColumn
cadpStatActive = _CadpStatActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 5),
    _CadpStatActive_Type()
)
cadpStatActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatActive.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatActive.setDescription("Set to true when this phy is currently the active phy. Set to false when this phy is not the currently active phy.")
_CadpStatSectionBIP8Errors_Type = Counter32
_CadpStatSectionBIP8Errors_Object = MibTableColumn
cadpStatSectionBIP8Errors = _CadpStatSectionBIP8Errors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 6),
    _CadpStatSectionBIP8Errors_Type()
)
cadpStatSectionBIP8Errors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatSectionBIP8Errors.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatSectionBIP8Errors.setDescription("The Bit Interleaved Parity 8 is an error checking code applied for quick isolation of faults. Each bit in the B octets is set to 1 or 0 as necessary to obtain even parity over the previous frame. The calculated BIP-8 code for frame N is compared with the BIP-8 code extracted from the B1 byte of frame N+1. Differences indicate that a section level bit error has occurred. Count of Section BIP-8 (Bit Interleaved Parity) errors that have been detected on this phy. ")
_CadpStatLineBIP824Errors_Type = Counter32
_CadpStatLineBIP824Errors_Object = MibTableColumn
cadpStatLineBIP824Errors = _CadpStatLineBIP824Errors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 7),
    _CadpStatLineBIP824Errors_Type()
)
cadpStatLineBIP824Errors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatLineBIP824Errors.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatLineBIP824Errors.setDescription("The Bit Interleaved Parity 8/24 is an error checking code based on even parity. The calculated BIP code for frame N is compared with the BIP-8/24 code extracted from the B2 byte(s) of frame N+1. Any differences indicate that a line layer bit error has occurred. Count of line bit interleaved partiy (BIP-8/24) errors on this phy. ")
_CadpStatLineFEBErrors_Type = Counter32
_CadpStatLineFEBErrors_Object = MibTableColumn
cadpStatLineFEBErrors = _CadpStatLineFEBErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 8),
    _CadpStatLineFEBErrors_Type()
)
cadpStatLineFEBErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatLineFEBErrors.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatLineFEBErrors.setDescription("The number of bits (binary 000 to 1000) in the previous BIP-8 that didn't match the even parity check are inserted by the transmitter. The receiver checks for this in the M0/M1 byte of the frame. A non-zero value (legal range is binary 0000 - 1000) indicates a line layer error in the remote end. Any other value is treated as no error. Count of Line Far End Bit Errors (FEBE) on this phy.")
_CadpStatPathBIP8Errors_Type = Counter32
_CadpStatPathBIP8Errors_Object = MibTableColumn
cadpStatPathBIP8Errors = _CadpStatPathBIP8Errors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 9),
    _CadpStatPathBIP8Errors_Type()
)
cadpStatPathBIP8Errors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatPathBIP8Errors.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatPathBIP8Errors.setDescription("The Bit Interleaved Parity 8 is an error checking code applied for quick isolation of faults. Each bit in the B octets is set to 1 or 0 as necessary to obtain even parity over the previous frame. The calculated BIP-8 code for frame N is compared with the BIP-8 code extracted from the B3 byte of frame N+1. Differences indicate that a Path level bit error has occurred. Count of Path BIP-8 (Bit Interleaved Parity) errors that have been detected on this phy.")
_CadpStatPathFEBErrors_Type = Counter32
_CadpStatPathFEBErrors_Object = MibTableColumn
cadpStatPathFEBErrors = _CadpStatPathFEBErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 10),
    _CadpStatPathFEBErrors_Type()
)
cadpStatPathFEBErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatPathFEBErrors.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatPathFEBErrors.setDescription("The number of B3 errors in the previous frame inserted by the transmitter. The receiver checks for this in the G1 byte of the frame. A non-zero value (legal range is binary 0000 - 1000) indicates a line layer error in the remote end. Any other value is treated as no error. Count of Path Far End Bit Errors (FEBE) on this phy.")
_CadpStatCorrectableHCSErrors_Type = Counter32
_CadpStatCorrectableHCSErrors_Object = MibTableColumn
cadpStatCorrectableHCSErrors = _CadpStatCorrectableHCSErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 11),
    _CadpStatCorrectableHCSErrors_Type()
)
cadpStatCorrectableHCSErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatCorrectableHCSErrors.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatCorrectableHCSErrors.setDescription("The Header Checksum (HCS) is a CRC-8 calculation over the first 4 octets of the ATM cell header. The received HCS is verified using the polynomial x^8 + x^2 + x + 1. The coset polynomial x^6 + x^4 + x^2 + 1, is added (modulo 2) to the received HCS octet before comparison with the calculated result. Cells with single bit error in the HCS byte are corrected. Cells with more than one bit error in the HCS byte are uncorrectable. Count of incoming cells on this phy with single bit error in the Header Checksum (HCS) byte")
_CadpStatUncorrectableHCSErrors_Type = Counter32
_CadpStatUncorrectableHCSErrors_Object = MibTableColumn
cadpStatUncorrectableHCSErrors = _CadpStatUncorrectableHCSErrors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 1, 1, 12),
    _CadpStatUncorrectableHCSErrors_Type()
)
cadpStatUncorrectableHCSErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatUncorrectableHCSErrors.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatUncorrectableHCSErrors.setDescription("The Header Checksum (HCS) is a CRC-8 calculation over the first 4 octets of the ATM cell header. The received HCS is verified using the polynomial x^8 + x^2 + x + 1. The coset polynomial x^6 + x^4 + x^2 + 1, is added (modulo 2) to the received HCS octet before comparison with the calculated result. Cells with single bit error in the HCS byte are corrected. Cells with more than one bit error in the HCS byte are uncorrectable. Count of uncorrectable Header Checksum (HCS) errors on this phy.")
_CadpStatOperActivePhy_Type = InterfaceIndexOrZero
_CadpStatOperActivePhy_Object = MibScalar
cadpStatOperActivePhy = _CadpStatOperActivePhy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 2),
    _CadpStatOperActivePhy_Type()
)
cadpStatOperActivePhy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cadpStatOperActivePhy.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatOperActivePhy.setDescription("Returns the ifIndex of the phy which is currently the active phy. A value of 0 indicates that no phy is currently active.")
_CadpStatAdminActivePhy_Type = InterfaceIndex
_CadpStatAdminActivePhy_Object = MibScalar
cadpStatAdminActivePhy = _CadpStatAdminActivePhy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 1, 1, 3),
    _CadpStatAdminActivePhy_Type()
)
cadpStatAdminActivePhy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cadpStatAdminActivePhy.setStatus("current")
if mibBuilder.loadTexts:
    cadpStatAdminActivePhy.setDescription("Returns the ifIndex of the phy which is the preferred active phy. A value of 0 indicates that no phy is currently active. Setting this object to a value different from its current value causes the ATM module to make the indicated phy active, and the active phy inactive. Setting this object to its current value has no effect. After performing the phy change, the agent will update all phy information (including cadpStatOperActivePhy) and send a ciscoAtmDualPhyChange trap.")
_CiscoAtmDualPhyMIBTrapPrefix_ObjectIdentity = ObjectIdentity
ciscoAtmDualPhyMIBTrapPrefix = _CiscoAtmDualPhyMIBTrapPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 2)
)
_CiscoAtmDualPhyMIBTraps_ObjectIdentity = ObjectIdentity
ciscoAtmDualPhyMIBTraps = _CiscoAtmDualPhyMIBTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 2, 0)
)
_CiscoAtmDualPhyMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAtmDualPhyMIBConformance = _CiscoAtmDualPhyMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 3)
)
_CiscoAtmDualPhyMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAtmDualPhyMIBCompliances = _CiscoAtmDualPhyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 3, 1)
)
_CiscoAtmDualPhyMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAtmDualPhyMIBGroups = _CiscoAtmDualPhyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 3, 2)
)

# Managed Objects groups

ciscoAtmDualPhyMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 3, 2, 1)
)
ciscoAtmDualPhyMIBGroup.setObjects(
      *(("CISCO-ATM-DUAL-PHY-MIB", "cadpStatLossOfSignal"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatFarEndReceiveFailure"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatActive"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatSectionBIP8Errors"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatLineBIP824Errors"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatLineFEBErrors"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatPathBIP8Errors"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatPathFEBErrors"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatCorrectableHCSErrors"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatUncorrectableHCSErrors"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatAdminActivePhy"),
        ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatOperActivePhy"))
)
if mibBuilder.loadTexts:
    ciscoAtmDualPhyMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAtmDualPhyMIBGroup.setDescription("A collection of objects providing ATM dual phy monitoring.")


# Notification objects

ciscoAtmDualPhyChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 2, 0, 1)
)
ciscoAtmDualPhyChange.setObjects(
    ("CISCO-ATM-DUAL-PHY-MIB", "cadpStatOperActivePhy")
)
if mibBuilder.loadTexts:
    ciscoAtmDualPhyChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmDualPhyChange.setDescription("A ciscoAtmDualPhyChange trap is sent when the active phy changes either because of a failure or because of user intervention (setting cadpStatAdminActivePhy, for example).")


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAtmDualPhyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 60, 3, 1, 1)
)
ciscoAtmDualPhyMIBCompliance.setObjects(
    ("CISCO-ATM-DUAL-PHY-MIB", "ciscoAtmDualPhyMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAtmDualPhyMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAtmDualPhyMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Atm Dual Phy MIB. This MIB is mandatory for all Cisco ATM products with multiple phy.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ATM-DUAL-PHY-MIB",
    **{"ciscoAtmDualPhyMIB": ciscoAtmDualPhyMIB,
       "ciscoAtmDualPhyMIBObjects": ciscoAtmDualPhyMIBObjects,
       "cadpStatistics": cadpStatistics,
       "cadpStatTable": cadpStatTable,
       "cadpStatEntry": cadpStatEntry,
       "cadpStatLossOfSignal": cadpStatLossOfSignal,
       "cadpStatFarEndReceiveFailure": cadpStatFarEndReceiveFailure,
       "cadpStatActive": cadpStatActive,
       "cadpStatSectionBIP8Errors": cadpStatSectionBIP8Errors,
       "cadpStatLineBIP824Errors": cadpStatLineBIP824Errors,
       "cadpStatLineFEBErrors": cadpStatLineFEBErrors,
       "cadpStatPathBIP8Errors": cadpStatPathBIP8Errors,
       "cadpStatPathFEBErrors": cadpStatPathFEBErrors,
       "cadpStatCorrectableHCSErrors": cadpStatCorrectableHCSErrors,
       "cadpStatUncorrectableHCSErrors": cadpStatUncorrectableHCSErrors,
       "cadpStatOperActivePhy": cadpStatOperActivePhy,
       "cadpStatAdminActivePhy": cadpStatAdminActivePhy,
       "ciscoAtmDualPhyMIBTrapPrefix": ciscoAtmDualPhyMIBTrapPrefix,
       "ciscoAtmDualPhyMIBTraps": ciscoAtmDualPhyMIBTraps,
       "ciscoAtmDualPhyChange": ciscoAtmDualPhyChange,
       "ciscoAtmDualPhyMIBConformance": ciscoAtmDualPhyMIBConformance,
       "ciscoAtmDualPhyMIBCompliances": ciscoAtmDualPhyMIBCompliances,
       "ciscoAtmDualPhyMIBCompliance": ciscoAtmDualPhyMIBCompliance,
       "ciscoAtmDualPhyMIBGroups": ciscoAtmDualPhyMIBGroups,
       "ciscoAtmDualPhyMIBGroup": ciscoAtmDualPhyMIBGroup}
)
