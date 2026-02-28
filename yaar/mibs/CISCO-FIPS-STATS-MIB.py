# SNMP MIB module (CISCO-FIPS-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-FIPS-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:18:59 2026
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

ciscoFipsStatsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999)
)
if mibBuilder.loadTexts:
    ciscoFipsStatsMIB.setRevisions(
        ("2003-03-10 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoFipsStatsMIB.setLastUpdated("200303100000Z")
if mibBuilder.loadTexts:
    ciscoFipsStatsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoFipsStatsMIB.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-fips-stats-mib@cisco.com")
if mibBuilder.loadTexts:
    ciscoFipsStatsMIB.setDescription("The Federal Information Processing Standards (FIPS) power-up self-test status MIB module")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoFipsStatsMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoFipsStatsMIBNotifs = _CiscoFipsStatsMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 0)
)
_CiscoFipsStatsMIBObjects_ObjectIdentity = ObjectIdentity
ciscoFipsStatsMIBObjects = _CiscoFipsStatsMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 1)
)
_CfipsStats_ObjectIdentity = ObjectIdentity
cfipsStats = _CfipsStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 1, 1)
)
_CfipsStatsGlobal_ObjectIdentity = ObjectIdentity
cfipsStatsGlobal = _CfipsStatsGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 1, 1, 1)
)


class _CfipsPostStatus_Type(Integer32):
    """Custom type cfipsPostStatus based on Integer32"""
    defaultValue = 4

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
        *(("running", 1),
          ("passed", 2),
          ("failed", 3),
          ("notAvailable", 4))
    )


_CfipsPostStatus_Type.__name__ = "Integer32"
_CfipsPostStatus_Object = MibScalar
cfipsPostStatus = _CfipsPostStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 1, 1, 1, 1),
    _CfipsPostStatus_Type()
)
cfipsPostStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cfipsPostStatus.setStatus("current")
if mibBuilder.loadTexts:
    cfipsPostStatus.setDescription("Indicates whether or not the FIPS power-up self-test passed.")
_CiscoFipsStatsMIBConform_ObjectIdentity = ObjectIdentity
ciscoFipsStatsMIBConform = _CiscoFipsStatsMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 2)
)
_CiscoFipsStatsMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoFipsStatsMIBCompliances = _CiscoFipsStatsMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 2, 1)
)
_CiscoFipsStatsMIBGroups_ObjectIdentity = ObjectIdentity
ciscoFipsStatsMIBGroups = _CiscoFipsStatsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 2, 2)
)

# Managed Objects groups

ciscoFipsStatsMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 2, 2, 1)
)
ciscoFipsStatsMIBGroup.setObjects(
    ("CISCO-FIPS-STATS-MIB", "cfipsPostStatus")
)
if mibBuilder.loadTexts:
    ciscoFipsStatsMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoFipsStatsMIBGroup.setDescription("The objects for FIPS configuration.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoFipsStatsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 999999, 2, 1, 1)
)
ciscoFipsStatsMIBCompliance.setObjects(
    ("CISCO-FIPS-STATS-MIB", "ciscoFipsStatsMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoFipsStatsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoFipsStatsMIBCompliance.setDescription("The compliance statement for agents which implement the CISCO FIPs Status MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-FIPS-STATS-MIB",
    **{"ciscoFipsStatsMIB": ciscoFipsStatsMIB,
       "ciscoFipsStatsMIBNotifs": ciscoFipsStatsMIBNotifs,
       "ciscoFipsStatsMIBObjects": ciscoFipsStatsMIBObjects,
       "cfipsStats": cfipsStats,
       "cfipsStatsGlobal": cfipsStatsGlobal,
       "cfipsPostStatus": cfipsPostStatus,
       "ciscoFipsStatsMIBConform": ciscoFipsStatsMIBConform,
       "ciscoFipsStatsMIBCompliances": ciscoFipsStatsMIBCompliances,
       "ciscoFipsStatsMIBCompliance": ciscoFipsStatsMIBCompliance,
       "ciscoFipsStatsMIBGroups": ciscoFipsStatsMIBGroups,
       "ciscoFipsStatsMIBGroup": ciscoFipsStatsMIBGroup}
)
