# SNMP MIB module (CISCO-AAL5-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AAL5-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:10 2026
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

(aal5VccEntry,) = mibBuilder.importSymbols(
    "ATM-MIB",
    "aal5VccEntry")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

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

ciscoAal5MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 66)
)
if mibBuilder.loadTexts:
    ciscoAal5MIB.setRevisions(
        ("2003-09-22 00:00",
         "2002-10-17 00:00",
         "1996-11-15 00:00")
    )
if mibBuilder.loadTexts:
    ciscoAal5MIB.setLastUpdated("200309220000Z")
if mibBuilder.loadTexts:
    ciscoAal5MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAal5MIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAal5MIB.setDescription("Cisco Enterprise AAL5 MIB file that provide AAL5 specific information that are either excluded by RFC 1695 or specific to Cisco product.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAal5MIBObjects_ObjectIdentity = ObjectIdentity
ciscoAal5MIBObjects = _CiscoAal5MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1)
)
_CAal5Connections_ObjectIdentity = ObjectIdentity
cAal5Connections = _CAal5Connections_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1)
)
_CAal5VccTable_Object = MibTable
cAal5VccTable = _CAal5VccTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cAal5VccTable.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccTable.setDescription("This table contains AAL5 VCC performance parameters beyond that provided by aal5VccEntry defined in RFC1695.")
_CAal5VccEntry_Object = MibTableRow
cAal5VccEntry = _CAal5VccEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cAal5VccEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccEntry.setDescription("This list contains the additional AAL5 VCC performance parameters beyond that provided by aal5VccEntry defined in RFC1695.")
_CAal5VccInPkts_Type = Counter32
_CAal5VccInPkts_Object = MibTableColumn
cAal5VccInPkts = _CAal5VccInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 1),
    _CAal5VccInPkts_Type()
)
cAal5VccInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccInPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cAal5VccInPkts.setDescription("The number of AAL5 CPCS PDUs received on this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccOutPkts_Type = Counter32
_CAal5VccOutPkts_Object = MibTableColumn
cAal5VccOutPkts = _CAal5VccOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 2),
    _CAal5VccOutPkts_Type()
)
cAal5VccOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccOutPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cAal5VccOutPkts.setDescription("The number of AAL5 CPCS PDUs transmitted on this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccInOctets_Type = Counter32
_CAal5VccInOctets_Object = MibTableColumn
cAal5VccInOctets = _CAal5VccInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 3),
    _CAal5VccInOctets_Type()
)
cAal5VccInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccInOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cAal5VccInOctets.setDescription("The number of AAL5 CPCS PDU octets received on this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccOutOctets_Type = Counter32
_CAal5VccOutOctets_Object = MibTableColumn
cAal5VccOutOctets = _CAal5VccOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 4),
    _CAal5VccOutOctets_Type()
)
cAal5VccOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccOutOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cAal5VccOutOctets.setDescription("The number of AAL5 CPCS PDU octets transmitted on this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccInDroppedPkts_Type = Counter32
_CAal5VccInDroppedPkts_Object = MibTableColumn
cAal5VccInDroppedPkts = _CAal5VccInDroppedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 5),
    _CAal5VccInDroppedPkts_Type()
)
cAal5VccInDroppedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccInDroppedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccInDroppedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cAal5VccInDroppedPkts.setDescription("The number of AAL5 CPCS PDUs dropped at the receive side of this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccOutDroppedPkts_Type = Counter32
_CAal5VccOutDroppedPkts_Object = MibTableColumn
cAal5VccOutDroppedPkts = _CAal5VccOutDroppedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 6),
    _CAal5VccOutDroppedPkts_Type()
)
cAal5VccOutDroppedPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedPkts.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedPkts.setUnits("packets")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedPkts.setDescription("The number of AAL5 CPCS PDUs dropped at the transmit side of this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccInDroppedOctets_Type = Counter32
_CAal5VccInDroppedOctets_Object = MibTableColumn
cAal5VccInDroppedOctets = _CAal5VccInDroppedOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 7),
    _CAal5VccInDroppedOctets_Type()
)
cAal5VccInDroppedOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccInDroppedOctets.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccInDroppedOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cAal5VccInDroppedOctets.setDescription("The number of AAL5 CPCS PDU Octets dropped at the receive side of this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccOutDroppedOctets_Type = Counter32
_CAal5VccOutDroppedOctets_Object = MibTableColumn
cAal5VccOutDroppedOctets = _CAal5VccOutDroppedOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 8),
    _CAal5VccOutDroppedOctets_Type()
)
cAal5VccOutDroppedOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedOctets.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedOctets.setDescription("The number of AAL5 CPCS PDU Octets dropped at the transmit side of this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccHCInPkts_Type = Counter64
_CAal5VccHCInPkts_Object = MibTableColumn
cAal5VccHCInPkts = _CAal5VccHCInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 9),
    _CAal5VccHCInPkts_Type()
)
cAal5VccHCInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccHCInPkts.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccHCInPkts.setDescription("This is 64bit (High Capacity) version of cAal5VccInPkts counters.")
_CAal5VccHCOutPkts_Type = Counter64
_CAal5VccHCOutPkts_Object = MibTableColumn
cAal5VccHCOutPkts = _CAal5VccHCOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 10),
    _CAal5VccHCOutPkts_Type()
)
cAal5VccHCOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccHCOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccHCOutPkts.setDescription("This is 64bit (High Capacity) version of cAal5VccOutPkts counters.")
_CAal5VccHCInOctets_Type = Counter64
_CAal5VccHCInOctets_Object = MibTableColumn
cAal5VccHCInOctets = _CAal5VccHCInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 11),
    _CAal5VccHCInOctets_Type()
)
cAal5VccHCInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccHCInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccHCInOctets.setDescription("This is 64bit (High Capacity) version of cAal5VccInOctets counters.")
_CAal5VccHCOutOctets_Type = Counter64
_CAal5VccHCOutOctets_Object = MibTableColumn
cAal5VccHCOutOctets = _CAal5VccHCOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 1, 1, 1, 1, 12),
    _CAal5VccHCOutOctets_Type()
)
cAal5VccHCOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccHCOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccHCOutOctets.setDescription("This is 64bit (High Capacity) version of cAal5VccOutOctets counters.")
_CiscoAal5MIBConformance_ObjectIdentity = ObjectIdentity
ciscoAal5MIBConformance = _CiscoAal5MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3)
)
_CiscoAal5MIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAal5MIBCompliances = _CiscoAal5MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3, 1)
)
_CiscoAal5MIBGroups_ObjectIdentity = ObjectIdentity
ciscoAal5MIBGroups = _CiscoAal5MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3, 2)
)
aal5VccEntry.registerAugmentions(
    ("CISCO-AAL5-MIB",
     "cAal5VccEntry")
)
cAal5VccEntry.setIndexNames(*aal5VccEntry.getIndexNames())

# Managed Objects groups

ciscoAal5MIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3, 2, 1)
)
ciscoAal5MIBGroup.setObjects(
      *(("CISCO-AAL5-MIB", "cAal5VccInPkts"),
        ("CISCO-AAL5-MIB", "cAal5VccOutPkts"),
        ("CISCO-AAL5-MIB", "cAal5VccInOctets"),
        ("CISCO-AAL5-MIB", "cAal5VccOutOctets"))
)
if mibBuilder.loadTexts:
    ciscoAal5MIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAal5MIBGroup.setDescription("A collection of objects providing AAL5 related parameters.")

ciscoAal5VcStatsExtMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3, 2, 2)
)
ciscoAal5VcStatsExtMIBGroup.setObjects(
      *(("CISCO-AAL5-MIB", "cAal5VccInDroppedPkts"),
        ("CISCO-AAL5-MIB", "cAal5VccOutDroppedPkts"),
        ("CISCO-AAL5-MIB", "cAal5VccInDroppedOctets"),
        ("CISCO-AAL5-MIB", "cAal5VccOutDroppedOctets"))
)
if mibBuilder.loadTexts:
    ciscoAal5VcStatsExtMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAal5VcStatsExtMIBGroup.setDescription("A collection of objects providing extension to AAL5 related vc drop statistics")

ciscoAal5MIBHCGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3, 2, 3)
)
ciscoAal5MIBHCGroup.setObjects(
      *(("CISCO-AAL5-MIB", "cAal5VccHCInPkts"),
        ("CISCO-AAL5-MIB", "cAal5VccHCOutPkts"),
        ("CISCO-AAL5-MIB", "cAal5VccHCInOctets"),
        ("CISCO-AAL5-MIB", "cAal5VccHCOutOctets"))
)
if mibBuilder.loadTexts:
    ciscoAal5MIBHCGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAal5MIBHCGroup.setDescription("A collection of objects providing 64bit AAL5 related parameters.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAal5MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3, 1, 1)
)
ciscoAal5MIBCompliance.setObjects(
    ("CISCO-AAL5-MIB", "ciscoAal5MIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAal5MIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAal5MIBCompliance.setDescription("The compliance statement for entities which implement this Cisco AAL5 MIB.")

ciscoAal5MIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3, 1, 2)
)
ciscoAal5MIBComplianceRev1.setObjects(
      *(("CISCO-AAL5-MIB", "ciscoAal5MIBGroup"),
        ("CISCO-AAL5-MIB", "ciscoAal5VcStatsExtMIBGroup"))
)
if mibBuilder.loadTexts:
    ciscoAal5MIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoAal5MIBComplianceRev1.setDescription("The compliance statement for entities which implement this Cisco AAL5 MIB.")

ciscoAal5MIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 66, 3, 1, 3)
)
ciscoAal5MIBComplianceRev2.setObjects(
      *(("CISCO-AAL5-MIB", "ciscoAal5MIBGroup"),
        ("CISCO-AAL5-MIB", "ciscoAal5VcStatsExtMIBGroup"),
        ("CISCO-AAL5-MIB", "ciscoAal5MIBHCGroup"))
)
if mibBuilder.loadTexts:
    ciscoAal5MIBComplianceRev2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAal5MIBComplianceRev2.setDescription("The compliance statement for entities which implement 64bit counters for Vcc received/transmit PDU and octets objects for Cisco AAL5 MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AAL5-MIB",
    **{"ciscoAal5MIB": ciscoAal5MIB,
       "ciscoAal5MIBObjects": ciscoAal5MIBObjects,
       "cAal5Connections": cAal5Connections,
       "cAal5VccTable": cAal5VccTable,
       "cAal5VccEntry": cAal5VccEntry,
       "cAal5VccInPkts": cAal5VccInPkts,
       "cAal5VccOutPkts": cAal5VccOutPkts,
       "cAal5VccInOctets": cAal5VccInOctets,
       "cAal5VccOutOctets": cAal5VccOutOctets,
       "cAal5VccInDroppedPkts": cAal5VccInDroppedPkts,
       "cAal5VccOutDroppedPkts": cAal5VccOutDroppedPkts,
       "cAal5VccInDroppedOctets": cAal5VccInDroppedOctets,
       "cAal5VccOutDroppedOctets": cAal5VccOutDroppedOctets,
       "cAal5VccHCInPkts": cAal5VccHCInPkts,
       "cAal5VccHCOutPkts": cAal5VccHCOutPkts,
       "cAal5VccHCInOctets": cAal5VccHCInOctets,
       "cAal5VccHCOutOctets": cAal5VccHCOutOctets,
       "ciscoAal5MIBConformance": ciscoAal5MIBConformance,
       "ciscoAal5MIBCompliances": ciscoAal5MIBCompliances,
       "ciscoAal5MIBCompliance": ciscoAal5MIBCompliance,
       "ciscoAal5MIBComplianceRev1": ciscoAal5MIBComplianceRev1,
       "ciscoAal5MIBComplianceRev2": ciscoAal5MIBComplianceRev2,
       "ciscoAal5MIBGroups": ciscoAal5MIBGroups,
       "ciscoAal5MIBGroup": ciscoAal5MIBGroup,
       "ciscoAal5VcStatsExtMIBGroup": ciscoAal5VcStatsExtMIBGroup,
       "ciscoAal5MIBHCGroup": ciscoAal5MIBHCGroup}
)
