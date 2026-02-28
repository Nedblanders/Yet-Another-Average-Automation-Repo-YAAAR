# SNMP MIB module (CISCO-AAL5-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-AAL5-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:05:08 2026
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

ciscoAal5ExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999)
)
if mibBuilder.loadTexts:
    ciscoAal5ExtMIB.setRevisions(
        ("2001-11-05 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoAal5ExtMIB.setLastUpdated("200111050000Z")
if mibBuilder.loadTexts:
    ciscoAal5ExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoAal5ExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-atm@cisco.com")
if mibBuilder.loadTexts:
    ciscoAal5ExtMIB.setDescription("This MIB is the RFC 1695 extension for Cisco product. It provides the additional AAL5 performance statistics of a VCC from RFC 1695.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoAal5ExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoAal5ExtMIBObjects = _CiscoAal5ExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1)
)
_CAal5ExtConnections_ObjectIdentity = ObjectIdentity
cAal5ExtConnections = _CAal5ExtConnections_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1)
)
_CAal5ExtVccTable_Object = MibTable
cAal5ExtVccTable = _CAal5ExtVccTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cAal5ExtVccTable.setStatus("current")
if mibBuilder.loadTexts:
    cAal5ExtVccTable.setDescription("This table contains AAL5 VCC performance parameters beyond that provided by aal5VccEntry defined in RFC1695 and AAL5 MIB.")
_CAal5ExtVccEntry_Object = MibTableRow
cAal5ExtVccEntry = _CAal5ExtVccEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cAal5ExtVccEntry.setStatus("current")
if mibBuilder.loadTexts:
    cAal5ExtVccEntry.setDescription("This list contains the additional AAL5 VCC performance parameters beyond that provided by aal5VccEntry defined in RFC1695.")
_CAal5VccInDroppedPkts_Type = Counter32
_CAal5VccInDroppedPkts_Object = MibTableColumn
cAal5VccInDroppedPkts = _CAal5VccInDroppedPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 1),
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
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 2),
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
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 3),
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
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 4),
    _CAal5VccOutDroppedOctets_Type()
)
cAal5VccOutDroppedOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedOctets.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedOctets.setDescription("The number of AAL5 CPCS PDU Octets dropped at the transmit side of this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccInCells_Type = Counter32
_CAal5VccInCells_Object = MibTableColumn
cAal5VccInCells = _CAal5VccInCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 5),
    _CAal5VccInCells_Type()
)
cAal5VccInCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccInCells.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccInCells.setUnits("cells")
if mibBuilder.loadTexts:
    cAal5VccInCells.setDescription("The number of AAL5 SAR cells received on this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccOutCells_Type = Counter32
_CAal5VccOutCells_Object = MibTableColumn
cAal5VccOutCells = _CAal5VccOutCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 6),
    _CAal5VccOutCells_Type()
)
cAal5VccOutCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccOutCells.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccOutCells.setUnits("cells")
if mibBuilder.loadTexts:
    cAal5VccOutCells.setDescription("The number of AAL5 SAR cells transmitted on this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccInDroppedCells_Type = Counter32
_CAal5VccInDroppedCells_Object = MibTableColumn
cAal5VccInDroppedCells = _CAal5VccInDroppedCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 7),
    _CAal5VccInDroppedCells_Type()
)
cAal5VccInDroppedCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccInDroppedCells.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccInDroppedCells.setUnits("cells")
if mibBuilder.loadTexts:
    cAal5VccInDroppedCells.setDescription("The number of AAL5 SAR cells dropped at the receive side of this AAL5 VCC at the interface associated with an AAL5 entity.")
_CAal5VccOutDroppedCells_Type = Counter32
_CAal5VccOutDroppedCells_Object = MibTableColumn
cAal5VccOutDroppedCells = _CAal5VccOutDroppedCells_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 1, 1, 1, 1, 8),
    _CAal5VccOutDroppedCells_Type()
)
cAal5VccOutDroppedCells.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedCells.setStatus("current")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedCells.setUnits("cells")
if mibBuilder.loadTexts:
    cAal5VccOutDroppedCells.setDescription("The number of AAL5 SAR cells dropped at the transmit side of this AAL5 VCC at the interface associated with an AAL5 entity.")
_CiscoAAL5ExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoAAL5ExtMIBConformance = _CiscoAAL5ExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2)
)
_CiscoAAL5ExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoAAL5ExtMIBCompliances = _CiscoAAL5ExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 1)
)
_CiscoAAL5ExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoAAL5ExtMIBGroups = _CiscoAAL5ExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2)
)
aal5VccEntry.registerAugmentions(
    ("CISCO-AAL5-EXT-MIB",
     "cAal5ExtVccEntry")
)
cAal5ExtVccEntry.setIndexNames(*aal5VccEntry.getIndexNames())

# Managed Objects groups

ciscoAal5ExtMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 2, 1)
)
ciscoAal5ExtMIBGroup.setObjects(
      *(("CISCO-AAL5-EXT-MIB", "cAal5VccInDroppedPkts"),
        ("CISCO-AAL5-EXT-MIB", "cAal5VccOutDroppedPkts"),
        ("CISCO-AAL5-EXT-MIB", "cAal5VccInDroppedOctets"),
        ("CISCO-AAL5-EXT-MIB", "cAal5VccOutDroppedOctets"),
        ("CISCO-AAL5-EXT-MIB", "cAal5VccInCells"),
        ("CISCO-AAL5-EXT-MIB", "cAal5VccOutCells"),
        ("CISCO-AAL5-EXT-MIB", "cAal5VccInDroppedCells"),
        ("CISCO-AAL5-EXT-MIB", "cAal5VccOutDroppedCells"))
)
if mibBuilder.loadTexts:
    ciscoAal5ExtMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoAal5ExtMIBGroup.setDescription("A collection of objects providing these extra AAL5 interface related statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoAAL5ExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 9999, 2, 1, 1)
)
ciscoAAL5ExtMIBCompliance.setObjects(
    ("CISCO-AAL5-EXT-MIB", "ciscoAal5ExtMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoAAL5ExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoAAL5ExtMIBCompliance.setDescription("The compliance statement for entities which implement this Cisco AAL5 EXT MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-AAL5-EXT-MIB",
    **{"ciscoAal5ExtMIB": ciscoAal5ExtMIB,
       "ciscoAal5ExtMIBObjects": ciscoAal5ExtMIBObjects,
       "cAal5ExtConnections": cAal5ExtConnections,
       "cAal5ExtVccTable": cAal5ExtVccTable,
       "cAal5ExtVccEntry": cAal5ExtVccEntry,
       "cAal5VccInDroppedPkts": cAal5VccInDroppedPkts,
       "cAal5VccOutDroppedPkts": cAal5VccOutDroppedPkts,
       "cAal5VccInDroppedOctets": cAal5VccInDroppedOctets,
       "cAal5VccOutDroppedOctets": cAal5VccOutDroppedOctets,
       "cAal5VccInCells": cAal5VccInCells,
       "cAal5VccOutCells": cAal5VccOutCells,
       "cAal5VccInDroppedCells": cAal5VccInDroppedCells,
       "cAal5VccOutDroppedCells": cAal5VccOutDroppedCells,
       "ciscoAAL5ExtMIBConformance": ciscoAAL5ExtMIBConformance,
       "ciscoAAL5ExtMIBCompliances": ciscoAAL5ExtMIBCompliances,
       "ciscoAAL5ExtMIBCompliance": ciscoAAL5ExtMIBCompliance,
       "ciscoAAL5ExtMIBGroups": ciscoAAL5ExtMIBGroups,
       "ciscoAal5ExtMIBGroup": ciscoAal5ExtMIBGroup}
)
