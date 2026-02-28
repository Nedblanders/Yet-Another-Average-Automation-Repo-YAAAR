# SNMP MIB module (CISCO-MAU-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MAU-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:49:11 2026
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

(ifJackEntry,
 ifMauIfIndex,
 ifMauIndex) = mibBuilder.importSymbols(
    "MAU-MIB",
    "ifJackEntry",
    "ifMauIfIndex",
    "ifMauIndex")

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

ciscoMauExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398)
)
if mibBuilder.loadTexts:
    ciscoMauExtMIB.setRevisions(
        ("2008-03-05 00:00",
         "2004-04-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoMauExtMIB.setLastUpdated("200803050000Z")
if mibBuilder.loadTexts:
    ciscoMauExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMauExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoMauExtMIB.setDescription("A MIB module for extending the MAU-MIB (RFC 3636) to add objects which provide additional management information about MAU or Jack not available in MAU-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CmExtMIBNotifs_ObjectIdentity = ObjectIdentity
cmExtMIBNotifs = _CmExtMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 0)
)
_CmExtMIBObjects_ObjectIdentity = ObjectIdentity
cmExtMIBObjects = _CmExtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1)
)
_CmExtMauConfig_ObjectIdentity = ObjectIdentity
cmExtMauConfig = _CmExtMauConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 1)
)
_CmExtJackConfigTable_Object = MibTable
cmExtJackConfigTable = _CmExtJackConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cmExtJackConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cmExtJackConfigTable.setReference("Reference RFC 3636, ifJackTable.")
if mibBuilder.loadTexts:
    cmExtJackConfigTable.setDescription("This table contains management information about MAUs attached to interfaces with managed jacks. The objects in this table are in addition to the objects in the ifJackTable.")
_CmExtJackConfigEntry_Object = MibTableRow
cmExtJackConfigEntry = _CmExtJackConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cmExtJackConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmExtJackConfigEntry.setReference("Reference RFC 3636, ifJackEntry")
if mibBuilder.loadTexts:
    cmExtJackConfigEntry.setDescription("An entry containing additional management information for a particular jack.")


class _CmExtJackState_Type(Integer32):
    """Custom type cmExtJackState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("inactive", 2))
    )


_CmExtJackState_Type.__name__ = "Integer32"
_CmExtJackState_Object = MibTableColumn
cmExtJackState = _CmExtJackState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 1, 1, 1, 1),
    _CmExtJackState_Type()
)
cmExtJackState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmExtJackState.setStatus("current")
if mibBuilder.loadTexts:
    cmExtJackState.setDescription("Indicates the state of a particular jack. Within a particular MAU, setting this to 'active' on a jack which is not the current active jack will deactivate the current active jack. Setting the current active jack to 'active' has no effect. A value of inactive(2) indicates that the jack is currently deactiveated. Setting this to 'inactive' has no effect. Of all the jacks connected to a MAU, at least one must be active at all times.")
_CmExtAutoMdixConfig_ObjectIdentity = ObjectIdentity
cmExtAutoMdixConfig = _CmExtAutoMdixConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 2)
)
_CmExtIfAutoMdixConfigTable_Object = MibTable
cmExtIfAutoMdixConfigTable = _CmExtIfAutoMdixConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cmExtIfAutoMdixConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cmExtIfAutoMdixConfigTable.setDescription("This table contains Auto-MDIX configuration information for MAUs attached to interfaces in the device. An entry appears in this table for each active Auto-MDIX capable MAU connected to interfaces in the device.")
_CmExtIfAutoMdixConfigEntry_Object = MibTableRow
cmExtIfAutoMdixConfigEntry = _CmExtIfAutoMdixConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 2, 1, 1)
)
cmExtIfAutoMdixConfigEntry.setIndexNames(
    (0, "MAU-MIB", "ifMauIfIndex"),
    (0, "MAU-MIB", "ifMauIndex"),
)
if mibBuilder.loadTexts:
    cmExtIfAutoMdixConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmExtIfAutoMdixConfigEntry.setDescription("An entry containing Auto-MDIX configuration information for a MAU connected to the interface.")
_CmExtIfAutoMdixEnabled_Type = TruthValue
_CmExtIfAutoMdixEnabled_Object = MibTableColumn
cmExtIfAutoMdixEnabled = _CmExtIfAutoMdixEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 2, 1, 1, 1),
    _CmExtIfAutoMdixEnabled_Type()
)
cmExtIfAutoMdixEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmExtIfAutoMdixEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmExtIfAutoMdixEnabled.setDescription("Specifies if Auto-MDIX feature is enabled on the MAU.")
_CmExtIfMau_ObjectIdentity = ObjectIdentity
cmExtIfMau = _CmExtIfMau_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 3)
)
_CmExtIfMauTrafficTable_Object = MibTable
cmExtIfMauTrafficTable = _CmExtIfMauTrafficTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cmExtIfMauTrafficTable.setStatus("current")
if mibBuilder.loadTexts:
    cmExtIfMauTrafficTable.setReference("ifMauTable defined in MAU-MIB [RFC 4836].")
if mibBuilder.loadTexts:
    cmExtIfMauTrafficTable.setDescription("The (conceptual) table that identifies the type of traffic carried by the interfaces associated with the MAUs in the device. This table is sparse dependant on ifMauTable.")
_CmExtIfMauTrafficEntry_Object = MibTableRow
cmExtIfMauTrafficEntry = _CmExtIfMauTrafficEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 3, 1, 1)
)
cmExtIfMauTrafficEntry.setIndexNames(
    (0, "MAU-MIB", "ifMauIfIndex"),
    (0, "MAU-MIB", "ifMauIndex"),
)
if mibBuilder.loadTexts:
    cmExtIfMauTrafficEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmExtIfMauTrafficEntry.setReference("ifMauTable defined in MAU-MIB [RFC 4836].")
if mibBuilder.loadTexts:
    cmExtIfMauTrafficEntry.setDescription("An entry (conceptual row) in the cmExtIfMauTrafficEntry. Each entry contains the type of traffic carried by the interface associated with the MAU identified by the indices.")


class _CmExtIfMauTrafficType_Type(Integer32):
    """Custom type cmExtIfMauTrafficType based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("adminControl", 2),
          ("user", 3))
    )


_CmExtIfMauTrafficType_Type.__name__ = "Integer32"
_CmExtIfMauTrafficType_Object = MibTableColumn
cmExtIfMauTrafficType = _CmExtIfMauTrafficType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 1, 3, 1, 1, 1),
    _CmExtIfMauTrafficType_Type()
)
cmExtIfMauTrafficType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmExtIfMauTrafficType.setStatus("current")
if mibBuilder.loadTexts:
    cmExtIfMauTrafficType.setDescription("This object is used to identify the type of traffic carried by the MAU. This object can take the following values other(1) - The traffic type is other than anything defined below adminControl(2) - This interface carries administrative and control traffic that is internal to the device user(3) - This interface carries the user data traffic")
_CmExtMIBConformance_ObjectIdentity = ObjectIdentity
cmExtMIBConformance = _CmExtMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2)
)
_CmExtMIBCompliances_ObjectIdentity = ObjectIdentity
cmExtMIBCompliances = _CmExtMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2, 1)
)
_CmExtMIBGroups_ObjectIdentity = ObjectIdentity
cmExtMIBGroups = _CmExtMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2, 2)
)
ifJackEntry.registerAugmentions(
    ("CISCO-MAU-EXT-MIB",
     "cmExtJackConfigEntry")
)
cmExtJackConfigEntry.setIndexNames(*ifJackEntry.getIndexNames())

# Managed Objects groups

cmExtJackConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2, 2, 1)
)
cmExtJackConfigGroup.setObjects(
    ("CISCO-MAU-EXT-MIB", "cmExtJackState")
)
if mibBuilder.loadTexts:
    cmExtJackConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmExtJackConfigGroup.setDescription("A collection of objects providing the configuration information about MAUs attached to interfaces with managed jacks.")

cmExtIfAutoMdixConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2, 2, 2)
)
cmExtIfAutoMdixConfigGroup.setObjects(
    ("CISCO-MAU-EXT-MIB", "cmExtIfAutoMdixEnabled")
)
if mibBuilder.loadTexts:
    cmExtIfAutoMdixConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmExtIfAutoMdixConfigGroup.setDescription("A collection of objects providing the configuration information of Auto-MDIX feature in the device.")

cmExtIfMauTrafficGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2, 2, 3)
)
cmExtIfMauTrafficGroup.setObjects(
    ("CISCO-MAU-EXT-MIB", "cmExtIfMauTrafficType")
)
if mibBuilder.loadTexts:
    cmExtIfMauTrafficGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmExtIfMauTrafficGroup.setDescription("Object that provides the type of traffic carried by MAUs in devices having admin or control traffic internal to the device.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmExtMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2, 1, 1)
)
cmExtMIBCompliance.setObjects(
    ("CISCO-MAU-EXT-MIB", "cmExtJackConfigGroup")
)
if mibBuilder.loadTexts:
    cmExtMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmExtMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco MAU extension MIB.")

cmExtMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2, 1, 2)
)
cmExtMIBCompliance2.setObjects(
      *(("CISCO-MAU-EXT-MIB", "cmExtJackConfigGroup"),
        ("CISCO-MAU-EXT-MIB", "cmExtIfAutoMdixConfigGroup"))
)
if mibBuilder.loadTexts:
    cmExtMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cmExtMIBCompliance2.setDescription("The compliance statement for entities which implement the Cisco MAU extension MIB.")

cmExtMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 398, 2, 1, 3)
)
cmExtMIBCompliance3.setObjects(
      *(("CISCO-MAU-EXT-MIB", "cmExtJackConfigGroup"),
        ("CISCO-MAU-EXT-MIB", "cmExtIfAutoMdixConfigGroup"),
        ("CISCO-MAU-EXT-MIB", "cmExtIfMauTrafficGroup"))
)
if mibBuilder.loadTexts:
    cmExtMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmExtMIBCompliance3.setDescription("The compliance statement for entities which implement the Cisco MAU extension MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MAU-EXT-MIB",
    **{"ciscoMauExtMIB": ciscoMauExtMIB,
       "cmExtMIBNotifs": cmExtMIBNotifs,
       "cmExtMIBObjects": cmExtMIBObjects,
       "cmExtMauConfig": cmExtMauConfig,
       "cmExtJackConfigTable": cmExtJackConfigTable,
       "cmExtJackConfigEntry": cmExtJackConfigEntry,
       "cmExtJackState": cmExtJackState,
       "cmExtAutoMdixConfig": cmExtAutoMdixConfig,
       "cmExtIfAutoMdixConfigTable": cmExtIfAutoMdixConfigTable,
       "cmExtIfAutoMdixConfigEntry": cmExtIfAutoMdixConfigEntry,
       "cmExtIfAutoMdixEnabled": cmExtIfAutoMdixEnabled,
       "cmExtIfMau": cmExtIfMau,
       "cmExtIfMauTrafficTable": cmExtIfMauTrafficTable,
       "cmExtIfMauTrafficEntry": cmExtIfMauTrafficEntry,
       "cmExtIfMauTrafficType": cmExtIfMauTrafficType,
       "cmExtMIBConformance": cmExtMIBConformance,
       "cmExtMIBCompliances": cmExtMIBCompliances,
       "cmExtMIBCompliance": cmExtMIBCompliance,
       "cmExtMIBCompliance2": cmExtMIBCompliance2,
       "cmExtMIBCompliance3": cmExtMIBCompliance3,
       "cmExtMIBGroups": cmExtMIBGroups,
       "cmExtJackConfigGroup": cmExtJackConfigGroup,
       "cmExtIfAutoMdixConfigGroup": cmExtIfAutoMdixConfigGroup,
       "cmExtIfMauTrafficGroup": cmExtIfMauTrafficGroup}
)
