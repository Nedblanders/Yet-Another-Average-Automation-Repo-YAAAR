# SNMP MIB module (CISCO-CAT6k-NAT-STAT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CAT6k-NAT-STAT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:08:53 2026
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

ciscoCat6kNatStatMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 861)
)
if mibBuilder.loadTexts:
    ciscoCat6kNatStatMIB.setRevisions(
        ("2019-06-11 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCat6kNatStatMIB.setLastUpdated("201906110000Z")
if mibBuilder.loadTexts:
    ciscoCat6kNatStatMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCat6kNatStatMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cat6000@cisco.com")
if mibBuilder.loadTexts:
    ciscoCat6kNatStatMIB.setDescription("The cisco catalyst 6000 Nat stat mib provides information about NAT platform specific statistics in the system")


# Types definitions


# TEXTUAL-CONVENTIONS



class NatType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2),
          ("mixed", 3),
          ("other", 4))
    )

    if mibBuilder.loadTexts:
        description = "Type of NAT"


class NetFlowType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("layer3", 1),
          ("mixed", 2))
    )

    if mibBuilder.loadTexts:
        description = "Type of Netflow"


class NatBool(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 0),
          ("enabled", 1))
    )

    if mibBuilder.loadTexts:
        description = "Boolean type in this mib"


# MIB Managed Objects in the order of their OIDs

_CiscoCat6kNatStatMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCat6kNatStatMIBObjects = _CiscoCat6kNatStatMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1)
)
_CiscoCat6kNatStatus_ObjectIdentity = ObjectIdentity
ciscoCat6kNatStatus = _CiscoCat6kNatStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2)
)
_CiscoCat6kNatType_Type = NatType
_CiscoCat6kNatType_Object = MibScalar
ciscoCat6kNatType = _CiscoCat6kNatType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2, 1),
    _CiscoCat6kNatType_Type()
)
ciscoCat6kNatType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCat6kNatType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatType.setDescription("NAT type can be Static, Dynamic, Mixed and other. Static should be displayed when static rules are hit. Dynamic should be displayed when dynamic rules are hit. If traffic hits rmap/pat rules, it should display as Other.")
_CiscoCat6kNatNetFlowType_Type = NetFlowType
_CiscoCat6kNatNetFlowType_Object = MibScalar
ciscoCat6kNatNetFlowType = _CiscoCat6kNatNetFlowType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2, 2),
    _CiscoCat6kNatNetFlowType_Type()
)
ciscoCat6kNatNetFlowType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCat6kNatNetFlowType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatNetFlowType.setDescription("Netflow type will be Layer-3 or Mixed. If the rules are hit based only on Layer 3 information, it should display as Layer-3.For static/dynamic nat it is L3,rmap and Pat uses L4 info and it is considered as Mixed.")
_CiscoCat6kNatFlowRecord_Type = NatBool
_CiscoCat6kNatFlowRecord_Object = MibScalar
ciscoCat6kNatFlowRecord = _CiscoCat6kNatFlowRecord_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2, 3),
    _CiscoCat6kNatFlowRecord_Type()
)
ciscoCat6kNatFlowRecord.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCat6kNatFlowRecord.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatFlowRecord.setDescription("This object shows whether ip nat create flow config is enabled or not. By default it will be in enabled state only.")
_CiscoCat6kNatDynamicEntryUtilization_Type = OctetString
_CiscoCat6kNatDynamicEntryUtilization_Object = MibScalar
ciscoCat6kNatDynamicEntryUtilization = _CiscoCat6kNatDynamicEntryUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2, 4),
    _CiscoCat6kNatDynamicEntryUtilization_Type()
)
ciscoCat6kNatDynamicEntryUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCat6kNatDynamicEntryUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatDynamicEntryUtilization.setDescription("This object gives total utilization of dynamic NAT entries present in the system.")
_CiscoCat6kNatStaticEntryUtilization_Type = OctetString
_CiscoCat6kNatStaticEntryUtilization_Object = MibScalar
ciscoCat6kNatStaticEntryUtilization = _CiscoCat6kNatStaticEntryUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2, 5),
    _CiscoCat6kNatStaticEntryUtilization_Type()
)
ciscoCat6kNatStaticEntryUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCat6kNatStaticEntryUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatStaticEntryUtilization.setDescription("This object gives total utilization of static NAT entries present in the system.")
_CiscoCat6kNatOtherEntryUtilization_Type = OctetString
_CiscoCat6kNatOtherEntryUtilization_Object = MibScalar
ciscoCat6kNatOtherEntryUtilization = _CiscoCat6kNatOtherEntryUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2, 6),
    _CiscoCat6kNatOtherEntryUtilization_Type()
)
ciscoCat6kNatOtherEntryUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCat6kNatOtherEntryUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatOtherEntryUtilization.setDescription("This object gives total utilization of other NAT (PAT,RMAP,Etc.) entries present in the system.")
_CiscoCat6kNatTotalEntryCount_Type = Counter32
_CiscoCat6kNatTotalEntryCount_Object = MibScalar
ciscoCat6kNatTotalEntryCount = _CiscoCat6kNatTotalEntryCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2, 7),
    _CiscoCat6kNatTotalEntryCount_Type()
)
ciscoCat6kNatTotalEntryCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCat6kNatTotalEntryCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatTotalEntryCount.setDescription("This object gives consolidated count of static as well as dynamic entries present in the system.")
_CiscoCat6kNatResourceUtilization_Type = OctetString
_CiscoCat6kNatResourceUtilization_Object = MibScalar
ciscoCat6kNatResourceUtilization = _CiscoCat6kNatResourceUtilization_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 1, 2, 8),
    _CiscoCat6kNatResourceUtilization_Type()
)
ciscoCat6kNatResourceUtilization.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoCat6kNatResourceUtilization.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatResourceUtilization.setDescription("Total system resource used by the system")
_CiscoCat6kNatStatMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCat6kNatStatMIBConformance = _CiscoCat6kNatStatMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 2)
)
_CiscoCat6kNatStatMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCat6kNatStatMIBCompliances = _CiscoCat6kNatStatMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 2, 1)
)
_CiscoCat6kNatStatMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCat6kNatStatMIBGroups = _CiscoCat6kNatStatMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 2, 2)
)

# Managed Objects groups

ciscoCat6kNatStatGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 2, 2, 1)
)
ciscoCat6kNatStatGroup.setObjects(
      *(("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatType"),
        ("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatNetFlowType"),
        ("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatFlowRecord"),
        ("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatDynamicEntryUtilization"),
        ("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatStaticEntryUtilization"),
        ("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatOtherEntryUtilization"),
        ("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatTotalEntryCount"),
        ("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatResourceUtilization"))
)
if mibBuilder.loadTexts:
    ciscoCat6kNatStatGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCat6kNatStatGroup.setDescription("A collection of objects providing status of NAT statistics")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCat6kNatStatMIBComplianceVer1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 861, 2, 1, 1)
)
ciscoCat6kNatStatMIBComplianceVer1.setObjects(
    ("CISCO-CAT6k-NAT-STAT-MIB", "ciscoCat6kNatStatGroup")
)
if mibBuilder.loadTexts:
    ciscoCat6kNatStatMIBComplianceVer1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCat6kNatStatMIBComplianceVer1.setDescription("The compliance statement for CISCO-CAT6k-NAT-STAT-MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CAT6k-NAT-STAT-MIB",
    **{"NatType": NatType,
       "NetFlowType": NetFlowType,
       "NatBool": NatBool,
       "ciscoCat6kNatStatMIB": ciscoCat6kNatStatMIB,
       "ciscoCat6kNatStatMIBObjects": ciscoCat6kNatStatMIBObjects,
       "ciscoCat6kNatStatus": ciscoCat6kNatStatus,
       "ciscoCat6kNatType": ciscoCat6kNatType,
       "ciscoCat6kNatNetFlowType": ciscoCat6kNatNetFlowType,
       "ciscoCat6kNatFlowRecord": ciscoCat6kNatFlowRecord,
       "ciscoCat6kNatDynamicEntryUtilization": ciscoCat6kNatDynamicEntryUtilization,
       "ciscoCat6kNatStaticEntryUtilization": ciscoCat6kNatStaticEntryUtilization,
       "ciscoCat6kNatOtherEntryUtilization": ciscoCat6kNatOtherEntryUtilization,
       "ciscoCat6kNatTotalEntryCount": ciscoCat6kNatTotalEntryCount,
       "ciscoCat6kNatResourceUtilization": ciscoCat6kNatResourceUtilization,
       "ciscoCat6kNatStatMIBConformance": ciscoCat6kNatStatMIBConformance,
       "ciscoCat6kNatStatMIBCompliances": ciscoCat6kNatStatMIBCompliances,
       "ciscoCat6kNatStatMIBComplianceVer1": ciscoCat6kNatStatMIBComplianceVer1,
       "ciscoCat6kNatStatMIBGroups": ciscoCat6kNatStatMIBGroups,
       "ciscoCat6kNatStatGroup": ciscoCat6kNatStatGroup}
)
