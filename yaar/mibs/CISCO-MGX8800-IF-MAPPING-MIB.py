# SNMP MIB module (CISCO-MGX8800-IF-MAPPING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX8800-IF-MAPPING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:03 2026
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

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

(InterfaceIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndex")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoMGX8800IfMappingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 7)
)
if mibBuilder.loadTexts:
    ciscoMGX8800IfMappingMIB.setRevisions(
        ("2004-05-25 00:00",
         "2004-04-30 00:00",
         "2003-12-04 00:00",
         "2003-03-20 00:00",
         "2002-10-21 00:00",
         "2002-10-16 00:00",
         "2002-05-21 00:00",
         "2002-02-17 00:00",
         "2001-10-16 00:00",
         "2001-07-08 00:00",
         "2000-02-12 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMGX8800IfMappingMIB.setLastUpdated("200405250000Z")
if mibBuilder.loadTexts:
    ciscoMGX8800IfMappingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMGX8800IfMappingMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMGX8800IfMappingMIB.setDescription("This MIB module is used for getting the ifIndex values given physical location and/or logical information. The physical information includes the slot, back-card and physical line, IMA group ID, MFR (Multilink Frame Relay) bundle etc. The logical information includes the logical interface or virtual interface number. In this MIB back card, bay, line module are used to refer to the back card. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CmimIfType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24)
        )
    )
    namedValues = NamedValues(
        *(("physicalLine", 1),
          ("atmIma", 2),
          ("atm", 3),
          ("atmVirtual", 4),
          ("ds1Inds3", 5),
          ("adjCardApsLine", 6),
          ("propAtm", 7),
          ("sonetVT", 8),
          ("imaGrpAtmPhy", 9),
          ("srmBertLine", 10),
          ("srmBertPort", 11),
          ("sonetPath", 12),
          ("ds3SonetPath", 13),
          ("atmSonetPath", 14),
          ("atmDs3SonetPath", 15),
          ("frameRelayPort", 16),
          ("ces", 17),
          ("ds1VTPath", 18),
          ("ds1Ds3SonetPath", 19),
          ("atmVciEndPt", 20),
          ("mfrBundle", 21),
          ("ppplink", 22),
          ("pppMpbundle", 23),
          ("lapd", 24))
    )

    if mibBuilder.loadTexts:
        description = "The interface types. "


# MIB Managed Objects in the order of their OIDs

_CmimMappingObjects_ObjectIdentity = ObjectIdentity
cmimMappingObjects = _CmimMappingObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 1)
)
_CmimPhysToIf_ObjectIdentity = ObjectIdentity
cmimPhysToIf = _CmimPhysToIf_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 1, 1)
)
_CmimPhysToIfTable_Object = MibTable
cmimPhysToIfTable = _CmimPhysToIfTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cmimPhysToIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cmimPhysToIfTable.setDescription("This table contains one or more rows, representing mappings of physical or logical interfaces to ifIndex values. ")
_CmimPhysToIfEntry_Object = MibTableRow
cmimPhysToIfEntry = _CmimPhysToIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 1, 1, 1, 1)
)
cmimPhysToIfEntry.setIndexNames(
    (0, "CISCO-MGX8800-IF-MAPPING-MIB", "cmimModuleIndex"),
    (0, "CISCO-MGX8800-IF-MAPPING-MIB", "cmimIfNumber"),
    (0, "CISCO-MGX8800-IF-MAPPING-MIB", "cmimIfType"),
)
if mibBuilder.loadTexts:
    cmimPhysToIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmimPhysToIfEntry.setDescription("Information about a particular physical interface or logical interface. ")
_CmimModuleIndex_Type = Unsigned32
_CmimModuleIndex_Object = MibTableColumn
cmimModuleIndex = _CmimModuleIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 1, 1, 1, 1, 1),
    _CmimModuleIndex_Type()
)
cmimModuleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmimModuleIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmimModuleIndex.setDescription("An index value that uniquely identifies the location of the module or a physical line. It has the information on slot number, back card and physical line number. Following is the mapping used for this object. Mapping used when cmimIfType is physicalLine(1), atm(3), adjCardApsLine(6), imaGrpAtmPhy(9) and mfrBundle(21) Bits 0-7 : Ignored Bits 8-15 : Back Card Number (0 - Ignored, 1-Top Back card 2 - Bottom Back card) Bits 16-23 : Logical slot number Bits 24-31 : Shelf number (1 - Currently, only value 1 is supported) Mapping used when cmimIfType is set to ds1Inds3(5), sonetVT(8), sonetPath(12), ds3SonetPath(13), atmSonetPath(14), atmDs3SonetPath(15), ds1VTPath(18), ds1Ds3SonetPath(19) and lapd(24) Bits 0-7 : DS3/E3/Sonet/Sdh physical line number Bits 8-15 : Back Card Number (0 - Ignored, 1-Top Back card 2 - Bottom Back card. Bits 16-23 : Logical slot number Bits 24-31 : Shelf number (1 - Currently, only value 1 is supported) Mapping used when cmimIfType is set to propAtm(7), frameRelayPort(16), ces(17), atmVciEndPt(20), ppplink(22) and pppMpbundle(23). Bits 0-7 : 0 Ignored Bits 8-15 : 0 Ignored Bits 16-23 : Logical slot number Bits 24-31 : Shelf number (1 - only value 1 is supported) Mapping used when cmimIfType is set to srmBertLine(10) or srmBertPort(11) Bits 0-7 : 0 Ignored Bits 8-15 : Logical slot number of NBSM Bits 16-23 : Logical slot number of SRM Bits 24-31 : Shelf number (1 - only value 1 is supported) ")
_CmimIfNumber_Type = Unsigned32
_CmimIfNumber_Object = MibTableColumn
cmimIfNumber = _CmimIfNumber_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 1, 1, 1, 1, 2),
    _CmimIfNumber_Type()
)
cmimIfNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmimIfNumber.setStatus("current")
if mibBuilder.loadTexts:
    cmimIfNumber.setDescription("An index value uniquely identifies the interface number (physical, logical) of the module. The value specified depends on the value specified in cmimIfType. cmimIfType cmimIfNumber ---------- ------------ physicalLine(1) physical line number atm(3) physical line number for atm phy number ds1Inds3(5) DS1/E1 line number in a DS3/E3 adjCardApsLine(6) adjacent card APS line number propAtm(7) set to 1, this is the only value supported at this time sonetVT(8) DSxN tributary in a sonet/sdh line imaGrpAtmPhy(9) atm ima group for atm phy number srmBertLine(10) physical line number of NBSM srmBertPort(11) logical port number of NBSM. sonetPath(12) STS-1/AU-3 Path Number atmSonetPath(14) STS-1/AU-3 Path Number ds3SonetPath(13) Bits 0..15 : STS-1/AU-3 Path Number Bits 16..31: 1 for STS-1/AU-3 or DS3 Number within AU-4 atmDs3SonetPath(15) Bits 0..15 : STS-1/AU-3 Path Number Bits 16..31: 1 for STS-1/AU-3 or DS3 Number within AU-4 frameRelayPort(16) logical port number for frame interface ces(17) logical port number of circuit emulation service interface ds1InVT(18) Bits 0..7 : VT Number Bits 8..15: VT group number Bits 16..31: STS-1/AU-3 Path Number ds1Ds3SonetPath(19) Bits 0..7 : ds1 Number Bits 8..15: ds3 Number Bits 16..31: STS Path Number atmVciEndPt(20) Bits 0..15 : VCI Bits 16..27: VPI Bits 28..31: Port(ATM) mfrBundle(21) Multilink Frame Relay bundle number ppplink(22) ppp index of the ppp interface pppMpbundle(23) mpbundle index of the mpbundle interface lapd(24) Bits 0..7 : ds0 number Bits 8..15 : VT number or ds1 number Bits 16..23: VT group (DS3 ignore it) Bits 24..31: STS or DS3 path ")
_CmimIfType_Type = CmimIfType
_CmimIfType_Object = MibTableColumn
cmimIfType = _CmimIfType_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 1, 1, 1, 1, 3),
    _CmimIfType_Type()
)
cmimIfType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmimIfType.setStatus("current")
if mibBuilder.loadTexts:
    cmimIfType.setDescription("The type of interface specified by cmimIfNumber.")
_CmimIfIndex_Type = InterfaceIndex
_CmimIfIndex_Object = MibTableColumn
cmimIfIndex = _CmimIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 1, 1, 1, 1, 4),
    _CmimIfIndex_Type()
)
cmimIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmimIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    cmimIfIndex.setDescription("The value of the instance of the ifIndex object, defined in MIB-II, for the interface corresponding to the INDEXes specified in the table. Note that the values returned for cmimIfType=srmBertLine(10) and cmimIfType=srmBertPort(11) will not have any entries in the IF-TABLE. ")
_CmimPhysToIfMIBConformance_ObjectIdentity = ObjectIdentity
cmimPhysToIfMIBConformance = _CmimPhysToIfMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 3)
)
_CmimPhysToIfMIBCompliances_ObjectIdentity = ObjectIdentity
cmimPhysToIfMIBCompliances = _CmimPhysToIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 3, 1)
)
_CmimPhysToIfMIBGroups_ObjectIdentity = ObjectIdentity
cmimPhysToIfMIBGroups = _CmimPhysToIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 3, 2)
)

# Managed Objects groups

cmimPhysToIfMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 3, 2, 1)
)
cmimPhysToIfMIBGroup.setObjects(
    ("CISCO-MGX8800-IF-MAPPING-MIB", "cmimIfIndex")
)
if mibBuilder.loadTexts:
    cmimPhysToIfMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmimPhysToIfMIBGroup.setDescription("This group has to be implemented on all MGX8800 series products. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmimPhysToIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 7, 3, 1, 1)
)
cmimPhysToIfMIBCompliance.setObjects(
    ("CISCO-MGX8800-IF-MAPPING-MIB", "cmimPhysToIfMIBGroup")
)
if mibBuilder.loadTexts:
    cmimPhysToIfMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmimPhysToIfMIBCompliance.setDescription("The compliance statement for cmimPhystoIfTable. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX8800-IF-MAPPING-MIB",
    **{"CmimIfType": CmimIfType,
       "ciscoMGX8800IfMappingMIB": ciscoMGX8800IfMappingMIB,
       "cmimMappingObjects": cmimMappingObjects,
       "cmimPhysToIf": cmimPhysToIf,
       "cmimPhysToIfTable": cmimPhysToIfTable,
       "cmimPhysToIfEntry": cmimPhysToIfEntry,
       "cmimModuleIndex": cmimModuleIndex,
       "cmimIfNumber": cmimIfNumber,
       "cmimIfType": cmimIfType,
       "cmimIfIndex": cmimIfIndex,
       "cmimPhysToIfMIBConformance": cmimPhysToIfMIBConformance,
       "cmimPhysToIfMIBCompliances": cmimPhysToIfMIBCompliances,
       "cmimPhysToIfMIBCompliance": cmimPhysToIfMIBCompliance,
       "cmimPhysToIfMIBGroups": cmimPhysToIfMIBGroups,
       "cmimPhysToIfMIBGroup": cmimPhysToIfMIBGroup}
)
