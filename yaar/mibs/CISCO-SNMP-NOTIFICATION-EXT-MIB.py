# SNMP MIB module (CISCO-SNMP-NOTIFICATION-EXT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNMP-NOTIFICATION-EXT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:33 2026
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

(snmpNotifyFilterEntry,) = mibBuilder.importSymbols(
    "SNMP-NOTIFICATION-MIB",
    "snmpNotifyFilterEntry")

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

ciscoSnmpNotificationExtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 408)
)
if mibBuilder.loadTexts:
    ciscoSnmpNotificationExtMIB.setRevisions(
        ("2004-05-12 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSnmpNotificationExtMIB.setLastUpdated("200405120000Z")
if mibBuilder.loadTexts:
    ciscoSnmpNotificationExtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnmpNotificationExtMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnmpNotificationExtMIB.setDescription("This MIB extends the functionality provided by SNMP-NOTIFICATION-MIB. This MIB provides for the aging of the notification filters specified in the SNMP-NOTIFICATION-MIB. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CsneMIBNotifs_ObjectIdentity = ObjectIdentity
csneMIBNotifs = _CsneMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 0)
)
_CsneMIBObjects_ObjectIdentity = ObjectIdentity
csneMIBObjects = _CsneMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 1)
)
_CsneNotifyObjects_ObjectIdentity = ObjectIdentity
csneNotifyObjects = _CsneNotifyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 1, 1)
)
_CsneSnmpNotifyFilterTable_Object = MibTable
csneSnmpNotifyFilterTable = _CsneSnmpNotifyFilterTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 1, 1, 1)
)
if mibBuilder.loadTexts:
    csneSnmpNotifyFilterTable.setStatus("current")
if mibBuilder.loadTexts:
    csneSnmpNotifyFilterTable.setDescription("This table contains objects which are used to configure notification filtering parameters and an entry in this table will augment the corresponding base entry in snmpNotifyFilterTable. When the csneFilterAdminTimer defined in this table expires, the entire row from the snmpNotifyFilterTable and the csneNotifyFilterTable will be removed. Thus, the csneNotifyFilterTable will provide an 'aging' capability to the snmpNotifyFilterTable entries. The 'age' of an entry will be defined in the csneFilterAdminTimer object. The snmpNotifyFilterProfileStatus is an object in the snmpNotifyFilterProfileTable. The snmpNotifyFilterProfileTable also contains the snmpNotifyFilterProfileName that is used to index into the snmpNotifyFilterTable (and consequently the csneNotifyFilterTable). If, due to the aging mechanism, there are no entries in the snmpNotifyFilterTable with an index corresponding to a snmpNotifyFilterProfileName say abc, then the corresponding entry in the snmpNotifyFilterProfileTable for abc will have its row status, snmpNotifyFilterProfileRowStatus, changed to 'notReady'. ")
_CsneSnmpNotifyFilterEntry_Object = MibTableRow
csneSnmpNotifyFilterEntry = _CsneSnmpNotifyFilterEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 1, 1, 1, 1)
)
if mibBuilder.loadTexts:
    csneSnmpNotifyFilterEntry.setStatus("current")
if mibBuilder.loadTexts:
    csneSnmpNotifyFilterEntry.setDescription("This entry augments the entries in snmpNotifyFilterEntry.")


class _CsneFilterAdminTimer_Type(Unsigned32):
    """Custom type csneFilterAdminTimer based on Unsigned32"""
    defaultValue = 15


_CsneFilterAdminTimer_Type.__name__ = "Unsigned32"
_CsneFilterAdminTimer_Object = MibTableColumn
csneFilterAdminTimer = _CsneFilterAdminTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 1, 1, 1, 1, 1),
    _CsneFilterAdminTimer_Type()
)
csneFilterAdminTimer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csneFilterAdminTimer.setStatus("current")
if mibBuilder.loadTexts:
    csneFilterAdminTimer.setDescription("This object specifies the time in units specified in csneFilterTimerUnit for which the notification specified in snmpNotifyFilterSubtree will remain active with the corresponding snmpNotifyFilterProfileName. If set to 0, it indicates that the corresponding snmpNotifyFilterSubtree will remain active forever. This value can be set when the snmpNotifyFilterRowStatus is active. If this is done, the csneFilterOperTimer will be refreshed to take the new value set in this object. ")
_CsneFilterOperTimer_Type = Unsigned32
_CsneFilterOperTimer_Object = MibTableColumn
csneFilterOperTimer = _CsneFilterOperTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 1, 1, 1, 1, 2),
    _CsneFilterOperTimer_Type()
)
csneFilterOperTimer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csneFilterOperTimer.setStatus("current")
if mibBuilder.loadTexts:
    csneFilterOperTimer.setDescription("This object specifies the time in units specified in csneFilterTimerUnit for which the notification specified in snmpNotifyFilterSubtree to remain active within the corresponding snmpNotifyFilterProfileName. When this value becomes 0, it indicates that the corresponding row in the snmpNotifyFilterTable has run through the time specified in csneFilterAdminTimer. This will cause the corresponding row to be deleted from the corresponding snmpNotifyFilterName. If snmpNotifyFilterRowStatus is notInService, then this object will not be decremented, i.e. the timer will not run. Once the snmpNotifyFilterRowStatus is transitioned to active, the timer will be refreshed with the value in csneFilterAdminTimer. Example: If a row indexed by snmpNotifyFilterProfileName abc and snmpNotifyFilterSubtree 1.2.3.1 is created for a csneFilterAdminTimer value of 10 units (as specified in csneFilterTimerUnit). Initially, the csneFilterAdminTimer and the csneFilterOperTimer will indicate 10 units. If the snmpNotifyFilterRowStatus is active, then the csneFilterOperTimer will start decrementing. Once the csneFilterOperTimer value reaches 0, it will cause the deletion of the row indexed by snmpNotifyFilterProfileName abc and snmpNotifyFilterSubtree 1.2.3.1. Now, if snmpNotifyFilterProfileName abc has no more active rows that it indexes, then, the snmpNotifyFilterProfileRowStatus for the snmpNotifyFilterProfileName of abc will be transitioned to notReady. ")


class _CsneFilterTimerUnit_Type(Integer32):
    """Custom type csneFilterTimerUnit based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("seconds", 1),
          ("minutes", 2),
          ("hours", 3))
    )


_CsneFilterTimerUnit_Type.__name__ = "Integer32"
_CsneFilterTimerUnit_Object = MibTableColumn
csneFilterTimerUnit = _CsneFilterTimerUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 1, 1, 1, 1, 3),
    _CsneFilterTimerUnit_Type()
)
csneFilterTimerUnit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csneFilterTimerUnit.setStatus("current")
if mibBuilder.loadTexts:
    csneFilterTimerUnit.setDescription("This object specifies the unit of time that is used for the csneFilterAdminTimer and csneFilerOperTimer objects.")
_CsneMIBConform_ObjectIdentity = ObjectIdentity
csneMIBConform = _CsneMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 2)
)
_CsneMIBCompliances_ObjectIdentity = ObjectIdentity
csneMIBCompliances = _CsneMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 2, 1)
)
_CsneMIBGroups_ObjectIdentity = ObjectIdentity
csneMIBGroups = _CsneMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 2, 2)
)
snmpNotifyFilterEntry.registerAugmentions(
    ("CISCO-SNMP-NOTIFICATION-EXT-MIB",
     "csneSnmpNotifyFilterEntry")
)
csneSnmpNotifyFilterEntry.setIndexNames(*snmpNotifyFilterEntry.getIndexNames())

# Managed Objects groups

csneNotifyFilterGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 2, 2, 1)
)
csneNotifyFilterGroup.setObjects(
      *(("CISCO-SNMP-NOTIFICATION-EXT-MIB", "csneFilterOperTimer"),
        ("CISCO-SNMP-NOTIFICATION-EXT-MIB", "csneFilterAdminTimer"),
        ("CISCO-SNMP-NOTIFICATION-EXT-MIB", "csneFilterTimerUnit"))
)
if mibBuilder.loadTexts:
    csneNotifyFilterGroup.setStatus("current")
if mibBuilder.loadTexts:
    csneNotifyFilterGroup.setDescription("Extension objects to the snmpNotifyFilterTable.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

csneMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 408, 2, 1, 1)
)
csneMIBCompliance.setObjects(
    ("CISCO-SNMP-NOTIFICATION-EXT-MIB", "csneNotifyFilterGroup")
)
if mibBuilder.loadTexts:
    csneMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csneMIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-SNMP-NOTIFICATION-EXT-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNMP-NOTIFICATION-EXT-MIB",
    **{"ciscoSnmpNotificationExtMIB": ciscoSnmpNotificationExtMIB,
       "csneMIBNotifs": csneMIBNotifs,
       "csneMIBObjects": csneMIBObjects,
       "csneNotifyObjects": csneNotifyObjects,
       "csneSnmpNotifyFilterTable": csneSnmpNotifyFilterTable,
       "csneSnmpNotifyFilterEntry": csneSnmpNotifyFilterEntry,
       "csneFilterAdminTimer": csneFilterAdminTimer,
       "csneFilterOperTimer": csneFilterOperTimer,
       "csneFilterTimerUnit": csneFilterTimerUnit,
       "csneMIBConform": csneMIBConform,
       "csneMIBCompliances": csneMIBCompliances,
       "csneMIBCompliance": csneMIBCompliance,
       "csneMIBGroups": csneMIBGroups,
       "csneNotifyFilterGroup": csneNotifyFilterGroup}
)
