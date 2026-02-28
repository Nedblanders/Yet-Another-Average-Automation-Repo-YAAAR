# SNMP MIB module (CISCO-DS0BUNDLE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-DS0BUNDLE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:13:26 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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
 RowStatus,
 TextualConvention,
 TestAndIncr) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TestAndIncr")


# MODULE-IDENTITY

ds0Bundle = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 32)
)
if mibBuilder.loadTexts:
    ds0Bundle.setLastUpdated("9805242010Z")
if mibBuilder.loadTexts:
    ds0Bundle.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ds0Bundle.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ds0Bundle.setDescription("The MIB module to describe DS0 Bundle interfaces objects. Note: This contains a subset of the MIB objects defined in DS0BUNDLE-MIB of draft-ietf-trunkmib-ds0-mib-06.txt, section 6; it does not include the DS0 Bonding group.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Dsx0BundleNextIndex_Type = TestAndIncr
_Dsx0BundleNextIndex_Object = MibScalar
dsx0BundleNextIndex = _Dsx0BundleNextIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 2),
    _Dsx0BundleNextIndex_Type()
)
dsx0BundleNextIndex.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx0BundleNextIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx0BundleNextIndex.setDescription("This object is used to assist the manager in selecting a value for dsx0BundleIndex. Because this object is of syntax TestAndIncr (see the SNMPv2-TC document, RFC1903) it can also be used to avoid race conditions with multiple managers trying to create rows in the table. If the result of the SET for dsx0BundleNextIndex is not success, this means the value has been changed from index (i.e. another manager used the value), so a new value is required. The algorithm is: done = false while done == false index = GET (dsx0BundleNextIndex.0) SET (dsx0BundleNextIndex.0=index) if (set failed) done = false else SET(dsx0BundleRowStatus.index=createAndGo) if (set failed) done = false else done = true other error handling")
_Dsx0BundleTable_Object = MibTable
dsx0BundleTable = _Dsx0BundleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 3)
)
if mibBuilder.loadTexts:
    dsx0BundleTable.setStatus("current")
if mibBuilder.loadTexts:
    dsx0BundleTable.setDescription("There is a row in this table for each ds0Bundle in the system. This table can be used to (indirectly) create rows in the ifTable with ifType = 'ds0Bundle(82)'.")
_Dsx0BundleEntry_Object = MibTableRow
dsx0BundleEntry = _Dsx0BundleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 3, 1)
)
dsx0BundleEntry.setIndexNames(
    (0, "CISCO-DS0BUNDLE-MIB", "dsx0BundleIndex"),
)
if mibBuilder.loadTexts:
    dsx0BundleEntry.setStatus("current")
if mibBuilder.loadTexts:
    dsx0BundleEntry.setDescription("There is a row in this table for each ds0Bundle interface.")


class _Dsx0BundleIndex_Type(Integer32):
    """Custom type dsx0BundleIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Dsx0BundleIndex_Type.__name__ = "Integer32"
_Dsx0BundleIndex_Object = MibTableColumn
dsx0BundleIndex = _Dsx0BundleIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 3, 1, 1),
    _Dsx0BundleIndex_Type()
)
dsx0BundleIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    dsx0BundleIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx0BundleIndex.setDescription("A unique identifier for a ds0Bundle. This is not the same value as ifIndex. This table is not indexed by ifIndex because the manager has to choose the index in a createable row and the agent must be allowed to select ifIndex values.")
_Dsx0BundleIfIndex_Type = InterfaceIndex
_Dsx0BundleIfIndex_Object = MibTableColumn
dsx0BundleIfIndex = _Dsx0BundleIfIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 3, 1, 2),
    _Dsx0BundleIfIndex_Type()
)
dsx0BundleIfIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx0BundleIfIndex.setStatus("current")
if mibBuilder.loadTexts:
    dsx0BundleIfIndex.setDescription("The ifIndex value the agent selected for the (new) ds0Bundle interface.")
_Dsx0BundleRowStatus_Type = RowStatus
_Dsx0BundleRowStatus_Object = MibTableColumn
dsx0BundleRowStatus = _Dsx0BundleRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 3, 1, 3),
    _Dsx0BundleRowStatus_Type()
)
dsx0BundleRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    dsx0BundleRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsx0BundleRowStatus.setDescription("This object is used to create and delete rows in this table.")
_Ds0BundleConformance_ObjectIdentity = ObjectIdentity
ds0BundleConformance = _Ds0BundleConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 4)
)
_Ds0BundleGroups_ObjectIdentity = ObjectIdentity
ds0BundleGroups = _Ds0BundleGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 4, 1)
)
_Ds0BundleCompliances_ObjectIdentity = ObjectIdentity
ds0BundleCompliances = _Ds0BundleCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 4, 2)
)

# Managed Objects groups

ds0BundleConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 4, 1, 2)
)
ds0BundleConfigGroup.setObjects(
      *(("CISCO-DS0BUNDLE-MIB", "dsx0BundleNextIndex"),
        ("CISCO-DS0BUNDLE-MIB", "dsx0BundleIfIndex"),
        ("CISCO-DS0BUNDLE-MIB", "dsx0BundleRowStatus"))
)
if mibBuilder.loadTexts:
    ds0BundleConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ds0BundleConfigGroup.setDescription("A collection of objects providing the ability to create a new ds0Bundle in the ifTable.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ds0BundleCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 32, 4, 2, 1)
)
ds0BundleCompliance.setObjects(
    ("CISCO-DS0BUNDLE-MIB", "ds0BundleConfigGroup")
)
if mibBuilder.loadTexts:
    ds0BundleCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ds0BundleCompliance.setDescription("The compliance statement for DS0Bundle interfaces.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-DS0BUNDLE-MIB",
    **{"ds0Bundle": ds0Bundle,
       "dsx0BundleNextIndex": dsx0BundleNextIndex,
       "dsx0BundleTable": dsx0BundleTable,
       "dsx0BundleEntry": dsx0BundleEntry,
       "dsx0BundleIndex": dsx0BundleIndex,
       "dsx0BundleIfIndex": dsx0BundleIfIndex,
       "dsx0BundleRowStatus": dsx0BundleRowStatus,
       "ds0BundleConformance": ds0BundleConformance,
       "ds0BundleGroups": ds0BundleGroups,
       "ds0BundleConfigGroup": ds0BundleConfigGroup,
       "ds0BundleCompliances": ds0BundleCompliances,
       "ds0BundleCompliance": ds0BundleCompliance}
)
