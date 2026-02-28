# SNMP MIB module (CISCO-NAT-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NAT-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:46 2026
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

(entPhysicalIndex,) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalIndex")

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

ciscoNATExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 532)
)
if mibBuilder.loadTexts:
    ciscoNATExtMIB.setRevisions(
        ("2006-06-05 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoNATExtMIB.setLastUpdated("200606050000Z")
if mibBuilder.loadTexts:
    ciscoNATExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNATExtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l4l7security@cisco.com")
if mibBuilder.loadTexts:
    ciscoNATExtMIB.setDescription("This MIB is an extension to the NAT-MIB. This MIB module includes objects for providing the NAT related statistics. Acronyms: NAT Network Address Translation. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoNatExtMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoNatExtMIBNotifs = _CiscoNatExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 0)
)
_CiscoNatExtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNatExtMIBObjects = _CiscoNatExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 1)
)
_CneAddrTranslationStatsTable_Object = MibTable
cneAddrTranslationStatsTable = _CneAddrTranslationStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 1, 1)
)
if mibBuilder.loadTexts:
    cneAddrTranslationStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    cneAddrTranslationStatsTable.setDescription("A table of NAT statistics in a managed system.")
_CneAddrTranslationStatsEntry_Object = MibTableRow
cneAddrTranslationStatsEntry = _CneAddrTranslationStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 1, 1, 1)
)
cneAddrTranslationStatsEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cneAddrTranslationStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    cneAddrTranslationStatsEntry.setDescription("An entry in the cneAddrTranslationStatsTable. This contains information about the NAT related statistics pertaining to a module. The entPhysicalIndex specifies the entry in entPhysicalTable with entPhysicalClass='module'.")
_CneAddrTranslationNumActive_Type = Gauge32
_CneAddrTranslationNumActive_Object = MibTableColumn
cneAddrTranslationNumActive = _CneAddrTranslationNumActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 1, 1, 1, 1),
    _CneAddrTranslationNumActive_Type()
)
cneAddrTranslationNumActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cneAddrTranslationNumActive.setStatus("current")
if mibBuilder.loadTexts:
    cneAddrTranslationNumActive.setUnits("Number of address translation entries")
if mibBuilder.loadTexts:
    cneAddrTranslationNumActive.setReference("This object is an aggregate of the objects natAddrBindNumberOfEntries and natAddrPortBindNumberOfEntries defined in the RFC 4008, NAT-MIB [RFC4008]. ")
if mibBuilder.loadTexts:
    cneAddrTranslationNumActive.setDescription("The total number of address translation entries that are currently available in the NAT device. This indicates the aggregate of the translation entries created from both the static and dynamic address translation mechanisms. ")
_CneAddrTranslationNumPeak_Type = Unsigned32
_CneAddrTranslationNumPeak_Object = MibTableColumn
cneAddrTranslationNumPeak = _CneAddrTranslationNumPeak_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 1, 1, 1, 2),
    _CneAddrTranslationNumPeak_Type()
)
cneAddrTranslationNumPeak.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cneAddrTranslationNumPeak.setStatus("current")
if mibBuilder.loadTexts:
    cneAddrTranslationNumPeak.setUnits("Number of address translation entries")
if mibBuilder.loadTexts:
    cneAddrTranslationNumPeak.setDescription("The maximum number of address translation entries that are active at any one time since the system startup. This indicates the high watermark of address translation entries that are active at any one time since the system startup. This object includes the translation entries created from both the static and dynamic address translation mechanisms. ")
_CneAddrTranslation1min_Type = Gauge32
_CneAddrTranslation1min_Object = MibTableColumn
cneAddrTranslation1min = _CneAddrTranslation1min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 1, 1, 1, 3),
    _CneAddrTranslation1min_Type()
)
cneAddrTranslation1min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cneAddrTranslation1min.setStatus("current")
if mibBuilder.loadTexts:
    cneAddrTranslation1min.setUnits("Address translation entries per second")
if mibBuilder.loadTexts:
    cneAddrTranslation1min.setDescription("The averaged number of address translation entries which the NAT device establishing per second, averaged over the last 1 minute. This object includes the translation entries created from both the static and dynamic address translation mechanisms. ")
_CneAddrTranslation5min_Type = Gauge32
_CneAddrTranslation5min_Object = MibTableColumn
cneAddrTranslation5min = _CneAddrTranslation5min_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 1, 1, 1, 4),
    _CneAddrTranslation5min_Type()
)
cneAddrTranslation5min.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cneAddrTranslation5min.setStatus("current")
if mibBuilder.loadTexts:
    cneAddrTranslation5min.setUnits("Address translation entries per second")
if mibBuilder.loadTexts:
    cneAddrTranslation5min.setDescription("The averaged number of address translation entries which the NAT device establishing per second, averaged over the last 5 minutes. This object includes the translation entries created from both the static and dynamic address translation mechanisms. ")
_CiscoNatExtMIBConformance_ObjectIdentity = ObjectIdentity
ciscoNatExtMIBConformance = _CiscoNatExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 2)
)
_CiscoNatExtMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoNatExtMIBCompliances = _CiscoNatExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 2, 1)
)
_CiscoNatExtMIBGroups_ObjectIdentity = ObjectIdentity
ciscoNatExtMIBGroups = _CiscoNatExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 2, 2)
)

# Managed Objects groups

ciscoNatExtAddrTransStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 2, 2, 1)
)
ciscoNatExtAddrTransStatsGroup.setObjects(
      *(("CISCO-NAT-EXT-MIB", "cneAddrTranslationNumActive"),
        ("CISCO-NAT-EXT-MIB", "cneAddrTranslationNumPeak"),
        ("CISCO-NAT-EXT-MIB", "cneAddrTranslation1min"),
        ("CISCO-NAT-EXT-MIB", "cneAddrTranslation5min"))
)
if mibBuilder.loadTexts:
    ciscoNatExtAddrTransStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoNatExtAddrTransStatsGroup.setDescription("This group contains the objects for NAT address translation related statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoNatExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 532, 2, 1, 1)
)
ciscoNatExtMIBCompliance.setObjects(
    ("CISCO-NAT-EXT-MIB", "ciscoNatExtAddrTransStatsGroup")
)
if mibBuilder.loadTexts:
    ciscoNatExtMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoNatExtMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-NAT-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NAT-EXT-MIB",
    **{"ciscoNATExtMIB": ciscoNATExtMIB,
       "ciscoNatExtMIBNotifs": ciscoNatExtMIBNotifs,
       "ciscoNatExtMIBObjects": ciscoNatExtMIBObjects,
       "cneAddrTranslationStatsTable": cneAddrTranslationStatsTable,
       "cneAddrTranslationStatsEntry": cneAddrTranslationStatsEntry,
       "cneAddrTranslationNumActive": cneAddrTranslationNumActive,
       "cneAddrTranslationNumPeak": cneAddrTranslationNumPeak,
       "cneAddrTranslation1min": cneAddrTranslation1min,
       "cneAddrTranslation5min": cneAddrTranslation5min,
       "ciscoNatExtMIBConformance": ciscoNatExtMIBConformance,
       "ciscoNatExtMIBCompliances": ciscoNatExtMIBCompliances,
       "ciscoNatExtMIBCompliance": ciscoNatExtMIBCompliance,
       "ciscoNatExtMIBGroups": ciscoNatExtMIBGroups,
       "ciscoNatExtAddrTransStatsGroup": ciscoNatExtAddrTransStatsGroup}
)
