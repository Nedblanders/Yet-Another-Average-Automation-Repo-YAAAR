# SNMP MIB module (CISCO-IF-CALL-SERVICE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IF-CALL-SERVICE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:42 2026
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

(BulkConfigResult,
 ConfigIterator) = mibBuilder.importSymbols(
    "CISCO-TC",
    "BulkConfigResult",
    "ConfigIterator")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(OwnerString,) = mibBuilder.importSymbols(
    "RMON-MIB",
    "OwnerString")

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

ciscoIfCallServiceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968)
)
if mibBuilder.loadTexts:
    ciscoIfCallServiceMIB.setRevisions(
        ("2003-04-25 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIfCallServiceMIB.setLastUpdated("200304250000Z")
if mibBuilder.loadTexts:
    ciscoIfCallServiceMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIfCallServiceMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-voice-gateway@cisco.com")
if mibBuilder.loadTexts:
    ciscoIfCallServiceMIB.setDescription("The MIB is used to manage call service state for interfaces on media gateway. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CIfCallServiceOperState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inService", 1),
          ("outOfService", 2),
          ("oosPending", 3))
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention defines the call connection related service state of an interface. The possible service states are: inService: An interface is ready for call connection setup. outOfService: The interface is in Out-Of-Service state. All calls will be destroyed on this interface by Call Agent. A call service state change message with FORCED method is sent to Call Agent. No new connections are allowed on the interface. oosPending: The interface is in Out-Of-Service state. All existing calls will not be affected on this interface. A call service state change message with GRACEFUL method is sent to Call Agent. No new connections are allowed. "


class CIfCallServiceAdminState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inService", 1),
          ("forcedOutOfService", 2),
          ("gracefulOutOfService", 3))
    )

    if mibBuilder.loadTexts:
        description = "This Textual Convention defines the service administrative state of an interface. The possible service administrative states are as follows: inService: The interface would be restored to in-service status and a call service state change with method RESTART message will be sent to Call Agent forcefulOutOfService: The interface would be in Out-Of-Service state. Any existing connections on the interface will deleted. A call service state change message with FORCED method will be sent to Call Agent. New connections would be blocked. gracefulOutOfService: The interface would be in Out-Of-Service state. Any existing connections on the interface are not affected. A call service state change message with GRACEFUL method will be sent to Call Agent. New connections would be blocked. "


# MIB Managed Objects in the order of their OIDs

_CiscoIfCallServiceMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIfCallServiceMIBNotifs = _CiscoIfCallServiceMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 0)
)
_CiscoIfCallServiceMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIfCallServiceMIBObjects = _CiscoIfCallServiceMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1)
)
_CicServiceConfig_ObjectIdentity = ObjectIdentity
cicServiceConfig = _CicServiceConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1)
)
_CicServiceTable_Object = MibTable
cicServiceTable = _CicServiceTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cicServiceTable.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceTable.setDescription("This table defines the parameters related to the call service state administration for the interfaces on media gateway. The possible interfaces include channelized sonet interface, DS1 interface, etc.. ")
_CicServiceEntry_Object = MibTableRow
cicServiceEntry = _CicServiceEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1, 1, 1)
)
cicServiceEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cicServiceEntry.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceEntry.setDescription("An entry containing service administration information applicable to a particular interface. ")
_CicServiceOperState_Type = CIfCallServiceOperState
_CicServiceOperState_Object = MibTableColumn
cicServiceOperState = _CicServiceOperState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1, 1, 1, 1),
    _CicServiceOperState_Type()
)
cicServiceOperState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cicServiceOperState.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceOperState.setDescription("This object indicates the current operating state of the service in the interface. The entry in this table is also in ifTable(the index of this table is ifIndex). The 'cicServiceOperState' of the entry is not only dependent on the 'cicServiceAdminState', it is also dependent on the 'ifOperStatus' of ifTable. The following is the relationship between 'cicServiceAdminState' and 'ifOperStatus': cicServiceOperState cicServiceAdminState ifOperStatus ---------------- ----------------- ------------ inService inService up outOfService forcefulOutOfService up oosPending gracefulOutOfService up outOfService inService down outOfService forcefulOutOfService down outOfService gracefulOutOfService down ")


class _CicServiceAdminState_Type(CIfCallServiceAdminState):
    """Custom type cicServiceAdminState based on CIfCallServiceAdminState"""
    defaultValue = 1


_CicServiceAdminState_Type.__name__ = "CIfCallServiceAdminState"
_CicServiceAdminState_Object = MibTableColumn
cicServiceAdminState = _CicServiceAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1, 1, 1, 2),
    _CicServiceAdminState_Type()
)
cicServiceAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicServiceAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceAdminState.setDescription("This object is used to change the desired service state of the interface. The operational service state of the interface is indicated by 'cicServiceOperState'. ")


class _CicServiceGraceTime_Type(Unsigned32):
    """Custom type cicServiceGraceTime based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CicServiceGraceTime_Type.__name__ = "Unsigned32"
_CicServiceGraceTime_Object = MibTableColumn
cicServiceGraceTime = _CicServiceGraceTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1, 1, 1, 3),
    _CicServiceGraceTime_Type()
)
cicServiceGraceTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicServiceGraceTime.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceGraceTime.setUnits("seconds")
if mibBuilder.loadTexts:
    cicServiceGraceTime.setDescription("This object specifies the amount of time before the existing call connections been gracefully shutdown in the interface when 'cicServiceAdminState' is set to 'gracefulOutOfService'. This object is not applicable if 'cicServiceAdminState' is set to 'forcefulOutOfService'. The value of 0 specifies that the service on the interface will not be put outOfService until the call connection over the interface is terminated. ")


class _CicServiceRepetition_Type(ConfigIterator):
    """Custom type cicServiceRepetition based on ConfigIterator"""
    defaultValue = 1


_CicServiceRepetition_Type.__name__ = "ConfigIterator"
_CicServiceRepetition_Object = MibTableColumn
cicServiceRepetition = _CicServiceRepetition_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1, 1, 1, 4),
    _CicServiceRepetition_Type()
)
cicServiceRepetition.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicServiceRepetition.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceRepetition.setDescription("This object is used to change service state to multiple interfaces by repeatedly applying the writable objects of cicServiceTable specified in the same SNMP PDU starting from the row specified by the instance value in INDEX for the number of rows specified in this object. The order of operation is iterated through the logical order of the interface. Whether the iteration will be applied across the physical boundary or not is depends upon the system implementation. The GET operation on this object will always return 1.")
_CicServiceRepeatOwner_Type = OwnerString
_CicServiceRepeatOwner_Object = MibTableColumn
cicServiceRepeatOwner = _CicServiceRepeatOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1, 1, 1, 5),
    _CicServiceRepeatOwner_Type()
)
cicServiceRepeatOwner.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicServiceRepeatOwner.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceRepeatOwner.setDescription("This object is used for error checking of the operation specified in 'cicServiceRepetition'. The value of this object is set by the SNMP manager with its own identifier at the same time as issuing the bulk operation by setting 'cicServiceRepetition'. This object and 'cicServiceRepetition' need to be in the same SNMP SET PDU. Later on, the SNMP manager should check the value of this object, if it is same as the name previously set, then the value of 'cicServiceRepeatResult' indicates the result of the bulk operation initiated by this SNMP manager. In the case that a SNMP manager do multi bulk operation, it is recommended that the SNMP manager choose to set this value to its IP Address so as to be unique. ")
_CicServiceRepeatResult_Type = BulkConfigResult
_CicServiceRepeatResult_Object = MibTableColumn
cicServiceRepeatResult = _CicServiceRepeatResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 1, 1, 1, 1, 6),
    _CicServiceRepeatResult_Type()
)
cicServiceRepeatResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cicServiceRepeatResult.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceRepeatResult.setDescription("This object is used for error checking of the operation specified in cicServiceRepetition. This object indicates the result of the bulk operation initiated by the SNMP manager specified in the value of 'cicServiceRepeatOwner'. ")
_CiscoIfCallServiceMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIfCallServiceMIBConformance = _CiscoIfCallServiceMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 2)
)
_CicServiceCompliances_ObjectIdentity = ObjectIdentity
cicServiceCompliances = _CicServiceCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 2, 1)
)
_CicServiceGroups_ObjectIdentity = ObjectIdentity
cicServiceGroups = _CicServiceGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 2, 2)
)

# Managed Objects groups

cicServiceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 2, 2, 1)
)
cicServiceGroup.setObjects(
      *(("CISCO-IF-CALL-SERVICE-MIB", "cicServiceOperState"),
        ("CISCO-IF-CALL-SERVICE-MIB", "cicServiceAdminState"),
        ("CISCO-IF-CALL-SERVICE-MIB", "cicServiceGraceTime"),
        ("CISCO-IF-CALL-SERVICE-MIB", "cicServiceRepetition"),
        ("CISCO-IF-CALL-SERVICE-MIB", "cicServiceRepeatOwner"),
        ("CISCO-IF-CALL-SERVICE-MIB", "cicServiceRepeatResult"))
)
if mibBuilder.loadTexts:
    cicServiceGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicServiceGroup.setDescription("A collection of objects for managing per interface basis call service state information. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cicServiceCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 9968, 2, 1, 1)
)
cicServiceCompliance.setObjects(
    ("CISCO-IF-CALL-SERVICE-MIB", "cicServiceGroup")
)
if mibBuilder.loadTexts:
    cicServiceCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cicServiceCompliance.setDescription("The compliance statement for interfaces which implement the CISCO-IF-CALL-SERVICE-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IF-CALL-SERVICE-MIB",
    **{"CIfCallServiceOperState": CIfCallServiceOperState,
       "CIfCallServiceAdminState": CIfCallServiceAdminState,
       "ciscoIfCallServiceMIB": ciscoIfCallServiceMIB,
       "ciscoIfCallServiceMIBNotifs": ciscoIfCallServiceMIBNotifs,
       "ciscoIfCallServiceMIBObjects": ciscoIfCallServiceMIBObjects,
       "cicServiceConfig": cicServiceConfig,
       "cicServiceTable": cicServiceTable,
       "cicServiceEntry": cicServiceEntry,
       "cicServiceOperState": cicServiceOperState,
       "cicServiceAdminState": cicServiceAdminState,
       "cicServiceGraceTime": cicServiceGraceTime,
       "cicServiceRepetition": cicServiceRepetition,
       "cicServiceRepeatOwner": cicServiceRepeatOwner,
       "cicServiceRepeatResult": cicServiceRepeatResult,
       "ciscoIfCallServiceMIBConformance": ciscoIfCallServiceMIBConformance,
       "cicServiceCompliances": cicServiceCompliances,
       "cicServiceCompliance": cicServiceCompliance,
       "cicServiceGroups": cicServiceGroups,
       "cicServiceGroup": cicServiceGroup}
)
