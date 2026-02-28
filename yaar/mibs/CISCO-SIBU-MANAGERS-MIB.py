# SNMP MIB module (CISCO-SIBU-MANAGERS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SIBU-MANAGERS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:03:17 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoSibuManagersMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46)
)
if mibBuilder.loadTexts:
    ciscoSibuManagersMIB.setRevisions(
        ("1998-10-23 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSibuManagersMIB.setLastUpdated("9810230000Z")
if mibBuilder.loadTexts:
    ciscoSibuManagersMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoSibuManagersMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-sibu@cisco.com")
if mibBuilder.loadTexts:
    ciscoSibuManagersMIB.setDescription("The MIB module that provides a simple configuration of management interfaces on managed devices.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSibuManagersMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSibuManagersMIBObjects = _CiscoSibuManagersMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1)
)
_CmIpConfig_ObjectIdentity = ObjectIdentity
cmIpConfig = _CmIpConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 1)
)


class _CmIpConfigMethod_Type(Integer32):
    """Custom type cmIpConfigMethod based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("manual", 1),
          ("bootp", 2))
    )


_CmIpConfigMethod_Type.__name__ = "Integer32"
_CmIpConfigMethod_Object = MibScalar
cmIpConfigMethod = _CmIpConfigMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 1, 1),
    _CmIpConfigMethod_Type()
)
cmIpConfigMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmIpConfigMethod.setStatus("current")
if mibBuilder.loadTexts:
    cmIpConfigMethod.setDescription("Indicates the management IP address is got from user configuration or from Bootp. The default value is 1. This value of this object determines how the device obtains its IP address. If set to manual(1), the ip address is the value configured by the user by setting the value of ipConfigIpAddress. If set to bootp(2), the IP address is obtained via the BootStrap Protocol (BOOTP).")


class _CmIpConfigAddress_Type(IpAddress):
    """Custom type cmIpConfigAddress based on IpAddress"""
    defaultHexValue = "00000000"


_CmIpConfigAddress_Type.__name__ = "IpAddress"
_CmIpConfigAddress_Object = MibScalar
cmIpConfigAddress = _CmIpConfigAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 1, 2),
    _CmIpConfigAddress_Type()
)
cmIpConfigAddress.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmIpConfigAddress.setStatus("current")
if mibBuilder.loadTexts:
    cmIpConfigAddress.setDescription("The device's administrative IP address. The device may automatically discover a value for this object using the BootStrap protocol (BOOTP). The object value is also duplicated in the MIB-II ipAddrTable. This object is writable only if the value of ipConfigMethod is set to manual(1). A write to this object will take effect immediately, replacing the previous address, if any. The default is 0.0.0.0, or no address.")


class _CmIpConfigSubnetMask_Type(IpAddress):
    """Custom type cmIpConfigSubnetMask based on IpAddress"""
    defaultHexValue = "00000000"


_CmIpConfigSubnetMask_Type.__name__ = "IpAddress"
_CmIpConfigSubnetMask_Object = MibScalar
cmIpConfigSubnetMask = _CmIpConfigSubnetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 1, 3),
    _CmIpConfigSubnetMask_Type()
)
cmIpConfigSubnetMask.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmIpConfigSubnetMask.setStatus("current")
if mibBuilder.loadTexts:
    cmIpConfigSubnetMask.setDescription("The device's administrative IP subnet mask. The device may automatically discover a value for this object using the BootStrap protocol (BOOTP). The object value is also duplicated in the MIB-II ipAddrTable. This object is writable only if the value of ipConfigMethod is set to manual(1). A write to this value will take effect immediately. The default value is 0.0.0.0, or no subnet mask.")


class _CmIpConfigDefaultGateway_Type(IpAddress):
    """Custom type cmIpConfigDefaultGateway based on IpAddress"""
    defaultHexValue = "00000000"


_CmIpConfigDefaultGateway_Type.__name__ = "IpAddress"
_CmIpConfigDefaultGateway_Object = MibScalar
cmIpConfigDefaultGateway = _CmIpConfigDefaultGateway_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 1, 4),
    _CmIpConfigDefaultGateway_Type()
)
cmIpConfigDefaultGateway.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmIpConfigDefaultGateway.setStatus("current")
if mibBuilder.loadTexts:
    cmIpConfigDefaultGateway.setDescription("The default gateway IP address is the address of the next hop router the switch uses to reach a non-local IP host when the switch does not know the return route. During a normal management protocol exchange with an IP client host, the switch simply sends its response onto the same route from which the request was received. The default gateway route is only used when the switch itself initiates an exchange, e.g., a TFTP upgrade, with the client. This object is writable only if the value of ipConfigMethod is set to manual(1). A write to this object will take effect immediately, replacing the previous address, if any. The default is 0.0.0.0, or no address.")
_CmConsoleConfig_ObjectIdentity = ObjectIdentity
cmConsoleConfig = _CmConsoleConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 2)
)


class _CmConsoleCLIInactiveTimeout_Type(Integer32):
    """Custom type cmConsoleCLIInactiveTimeout based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(30, 65500),
    )


_CmConsoleCLIInactiveTimeout_Type.__name__ = "Integer32"
_CmConsoleCLIInactiveTimeout_Object = MibScalar
cmConsoleCLIInactiveTimeout = _CmConsoleCLIInactiveTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 2, 1),
    _CmConsoleCLIInactiveTimeout_Type()
)
cmConsoleCLIInactiveTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmConsoleCLIInactiveTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cmConsoleCLIInactiveTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cmConsoleCLIInactiveTimeout.setDescription("The number of seconds of command line console session inactivity to wait before ending the session. Once a session has ended, the user must resupply the cli console password to regain access. A value of 0 indicates no timeout, and is the default value.")


class _CmConsoleCLIPasswordMaxAttempts_Type(Integer32):
    """Custom type cmConsoleCLIPasswordMaxAttempts based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65500),
    )


_CmConsoleCLIPasswordMaxAttempts_Type.__name__ = "Integer32"
_CmConsoleCLIPasswordMaxAttempts_Object = MibScalar
cmConsoleCLIPasswordMaxAttempts = _CmConsoleCLIPasswordMaxAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 2, 2),
    _CmConsoleCLIPasswordMaxAttempts_Type()
)
cmConsoleCLIPasswordMaxAttempts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmConsoleCLIPasswordMaxAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cmConsoleCLIPasswordMaxAttempts.setUnits("attempts")
if mibBuilder.loadTexts:
    cmConsoleCLIPasswordMaxAttempts.setDescription("The number of consecutive invalid password attempts allowed before the command line console is shut down (kept silent) for a configured duration. A zero value permits unlimited attempts. The default value is 3.")


class _CmConsoleCLISilentTime_Type(Integer32):
    """Custom type cmConsoleCLISilentTime based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65500),
    )


_CmConsoleCLISilentTime_Type.__name__ = "Integer32"
_CmConsoleCLISilentTime_Object = MibScalar
cmConsoleCLISilentTime = _CmConsoleCLISilentTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 2, 3),
    _CmConsoleCLISilentTime_Type()
)
cmConsoleCLISilentTime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmConsoleCLISilentTime.setStatus("current")
if mibBuilder.loadTexts:
    cmConsoleCLISilentTime.setDescription("The number of minutes during which the command line console will be unavailable after repeated failed attempts to logon. A zero value specifies no silent time, and is the default value.")


class _CmConsoleWebAdminState_Type(Integer32):
    """Custom type cmConsoleWebAdminState based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CmConsoleWebAdminState_Type.__name__ = "Integer32"
_CmConsoleWebAdminState_Object = MibScalar
cmConsoleWebAdminState = _CmConsoleWebAdminState_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 2, 4),
    _CmConsoleWebAdminState_Type()
)
cmConsoleWebAdminState.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmConsoleWebAdminState.setStatus("current")
if mibBuilder.loadTexts:
    cmConsoleWebAdminState.setDescription("This variable enables or disables the Web console interface. The default value is enabled(1). Enabling the console provides access to management via the web console.")


class _CmConsoleWebHttpPort_Type(Integer32):
    """Custom type cmConsoleWebHttpPort based on Integer32"""
    defaultValue = 80

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CmConsoleWebHttpPort_Type.__name__ = "Integer32"
_CmConsoleWebHttpPort_Object = MibScalar
cmConsoleWebHttpPort = _CmConsoleWebHttpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 2, 5),
    _CmConsoleWebHttpPort_Type()
)
cmConsoleWebHttpPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmConsoleWebHttpPort.setStatus("current")
if mibBuilder.loadTexts:
    cmConsoleWebHttpPort.setDescription("This variable allows the user to configure a specific port on which the HTTP server for the web console will listen for TCP connections. Port number 23 is prohibitted for preventing from disturbing telnet port.")
_CmSnmpSetManager_ObjectIdentity = ObjectIdentity
cmSnmpSetManager = _CmSnmpSetManager_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 3)
)
_CmSnmpSetManagerTable_Object = MibTable
cmSnmpSetManagerTable = _CmSnmpSetManagerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cmSnmpSetManagerTable.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpSetManagerTable.setDescription("Table containing a list of IP addresses of workstations permitted to issue SNMP SET requests. Such a workstation is called a Set Manager. If this table is empty then any SET request with a matching SET community string is allowed. If at least one Set manager is specified, then an incoming SET request must have its source IP address matched against an entry in this table before the SET is allowed. An entry can be created and deleted via SNMP, command line interface, or web console.")
_CmSnmpSetManagerEntry_Object = MibTableRow
cmSnmpSetManagerEntry = _CmSnmpSetManagerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 3, 1, 1)
)
cmSnmpSetManagerEntry.setIndexNames(
    (0, "CISCO-SIBU-MANAGERS-MIB", "cmSnmpSetManagerAddr"),
)
if mibBuilder.loadTexts:
    cmSnmpSetManagerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpSetManagerEntry.setDescription("An IP address of a manager station allowed to issue SET requests to this management agent.")
_CmSnmpSetManagerAddr_Type = IpAddress
_CmSnmpSetManagerAddr_Object = MibTableColumn
cmSnmpSetManagerAddr = _CmSnmpSetManagerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 3, 1, 1, 1),
    _CmSnmpSetManagerAddr_Type()
)
cmSnmpSetManagerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmSnmpSetManagerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpSetManagerAddr.setDescription("The SET Manager is assumed to be Internet UDP/IP based. And this is the manager's IP address.")
_CmSnmpSetManagerRowStatus_Type = RowStatus
_CmSnmpSetManagerRowStatus_Object = MibTableColumn
cmSnmpSetManagerRowStatus = _CmSnmpSetManagerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 3, 1, 1, 2),
    _CmSnmpSetManagerRowStatus_Type()
)
cmSnmpSetManagerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmSnmpSetManagerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpSetManagerRowStatus.setDescription("The status of this conceptual row. The row can be set to active, createAndGo, and destroy. On creation, all objects in an entry must be created in the same request.")
_CmSnmpTrapManager_ObjectIdentity = ObjectIdentity
cmSnmpTrapManager = _CmSnmpTrapManager_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 4)
)
_CmSnmpTrapManagerTable_Object = MibTable
cmSnmpTrapManagerTable = _CmSnmpTrapManagerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cmSnmpTrapManagerTable.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpTrapManagerTable.setDescription("Table containing a list of Network Management Stations that are to receive traps generated by this Network Management Agent. Such an NMS is called a Trap Manager. An entry can be created and deleted via SNMP, command line interface or web console.")
_CmSnmpTrapManagerEntry_Object = MibTableRow
cmSnmpTrapManagerEntry = _CmSnmpTrapManagerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 4, 1, 1)
)
cmSnmpTrapManagerEntry.setIndexNames(
    (0, "CISCO-SIBU-MANAGERS-MIB", "cmSnmpTrapManagerAddr"),
)
if mibBuilder.loadTexts:
    cmSnmpTrapManagerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpTrapManagerEntry.setDescription("A destination address and community string to a particular trap manager.")
_CmSnmpTrapManagerAddr_Type = IpAddress
_CmSnmpTrapManagerAddr_Object = MibTableColumn
cmSnmpTrapManagerAddr = _CmSnmpTrapManagerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 4, 1, 1, 1),
    _CmSnmpTrapManagerAddr_Type()
)
cmSnmpTrapManagerAddr.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmSnmpTrapManagerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpTrapManagerAddr.setDescription("The trap manager is assumed to be Internet UDP/IP based. And this is the manager's IP address.")


class _CmSnmpTrapManagerCommunity_Type(DisplayString):
    """Custom type cmSnmpTrapManagerCommunity based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CmSnmpTrapManagerCommunity_Type.__name__ = "DisplayString"
_CmSnmpTrapManagerCommunity_Object = MibTableColumn
cmSnmpTrapManagerCommunity = _CmSnmpTrapManagerCommunity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 4, 1, 1, 2),
    _CmSnmpTrapManagerCommunity_Type()
)
cmSnmpTrapManagerCommunity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmSnmpTrapManagerCommunity.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpTrapManagerCommunity.setDescription("Community string used for traps sent to this trap manager.")
_CmSnmpTrapManagerRowStatus_Type = RowStatus
_CmSnmpTrapManagerRowStatus_Object = MibTableColumn
cmSnmpTrapManagerRowStatus = _CmSnmpTrapManagerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 1, 4, 1, 1, 3),
    _CmSnmpTrapManagerRowStatus_Type()
)
cmSnmpTrapManagerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cmSnmpTrapManagerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmSnmpTrapManagerRowStatus.setDescription("The status of this conceptual row. The row can be set to active, createAndGo, and destroy. On creation, all objects in an entry must be created in the same request.")
_CiscoSibuManagersNotifications_ObjectIdentity = ObjectIdentity
ciscoSibuManagersNotifications = _CiscoSibuManagersNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 2)
)
_CiscoSibuManagersNotificationsPrefix_ObjectIdentity = ObjectIdentity
ciscoSibuManagersNotificationsPrefix = _CiscoSibuManagersNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 2, 0)
)
_CiscoSibuManagersMIBComformance_ObjectIdentity = ObjectIdentity
ciscoSibuManagersMIBComformance = _CiscoSibuManagersMIBComformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3)
)
_CiscoSibuManagersMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSibuManagersMIBCompliances = _CiscoSibuManagersMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3, 1)
)
_CiscoSibuManagersMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSibuManagersMIBGroups = _CiscoSibuManagersMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3, 2)
)

# Managed Objects groups

ciscoSibuManagersIpConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3, 2, 1)
)
ciscoSibuManagersIpConfigGroup.setObjects(
      *(("CISCO-SIBU-MANAGERS-MIB", "cmIpConfigMethod"),
        ("CISCO-SIBU-MANAGERS-MIB", "cmIpConfigAddress"),
        ("CISCO-SIBU-MANAGERS-MIB", "cmIpConfigSubnetMask"),
        ("CISCO-SIBU-MANAGERS-MIB", "cmIpConfigDefaultGateway"))
)
if mibBuilder.loadTexts:
    ciscoSibuManagersIpConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSibuManagersIpConfigGroup.setDescription("A collection of objects to configure IP address for remote management.")

ciscoSibuManagersCLIConsoleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3, 2, 2)
)
ciscoSibuManagersCLIConsoleGroup.setObjects(
      *(("CISCO-SIBU-MANAGERS-MIB", "cmConsoleCLIInactiveTimeout"),
        ("CISCO-SIBU-MANAGERS-MIB", "cmConsoleCLIPasswordMaxAttempts"),
        ("CISCO-SIBU-MANAGERS-MIB", "cmConsoleCLISilentTime"))
)
if mibBuilder.loadTexts:
    ciscoSibuManagersCLIConsoleGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSibuManagersCLIConsoleGroup.setDescription("A collection of objects to configure command line interface console access.")

ciscoSibuManagersWebConsoleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3, 2, 3)
)
ciscoSibuManagersWebConsoleGroup.setObjects(
      *(("CISCO-SIBU-MANAGERS-MIB", "cmConsoleWebAdminState"),
        ("CISCO-SIBU-MANAGERS-MIB", "cmConsoleWebHttpPort"))
)
if mibBuilder.loadTexts:
    ciscoSibuManagersWebConsoleGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSibuManagersWebConsoleGroup.setDescription("A collection of objects to configure web console access.")

ciscoSibuManagersSnmpSetManagerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3, 2, 4)
)
ciscoSibuManagersSnmpSetManagerGroup.setObjects(
    ("CISCO-SIBU-MANAGERS-MIB", "cmSnmpSetManagerRowStatus")
)
if mibBuilder.loadTexts:
    ciscoSibuManagersSnmpSetManagerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSibuManagersSnmpSetManagerGroup.setDescription("A collection of objects to configure SNMP set manager restrictions.")

ciscoSibuManagersSnmpTrapManagerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3, 2, 5)
)
ciscoSibuManagersSnmpTrapManagerGroup.setObjects(
      *(("CISCO-SIBU-MANAGERS-MIB", "cmSnmpTrapManagerCommunity"),
        ("CISCO-SIBU-MANAGERS-MIB", "cmSnmpTrapManagerRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoSibuManagersSnmpTrapManagerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoSibuManagersSnmpTrapManagerGroup.setDescription("A collection of objects to configure trap managers.")


# Notification objects

ciscoSibuManagersConsoleLogonIntruder = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 2, 0, 1)
)
if mibBuilder.loadTexts:
    ciscoSibuManagersConsoleLogonIntruder.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSibuManagersConsoleLogonIntruder.setDescription("A user is repeatedly trying to logon using an invalid password. The number of attempts exceeds the preset limit given in consolePasswordMaxAttempts. Depending on how the object cmConsoleSilentTime is configured, the switch may shut down the command line interface console following the generation of this trap.")


# Notifications groups


# Agent capabilities


# Module compliance

ciscoSibuManagersCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 46, 3, 1, 1)
)
ciscoSibuManagersCompliance.setObjects(
      *(("CISCO-SIBU-MANAGERS-MIB", "ciscoSibuManagersIpConfigGroup"),
        ("CISCO-SIBU-MANAGERS-MIB", "ciscoSibuManagersCLIConsoleGroup"),
        ("CISCO-SIBU-MANAGERS-MIB", "ciscoSibuManagersWebConsoleGroup"),
        ("CISCO-SIBU-MANAGERS-MIB", "ciscoSibuManagersSnmpSetManagerGroup"),
        ("CISCO-SIBU-MANAGERS-MIB", "ciscoSibuManagersSnmpTrapManagerGroup"))
)
if mibBuilder.loadTexts:
    ciscoSibuManagersCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSibuManagersCompliance.setDescription("The compliance statement for the Cisco Managers MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SIBU-MANAGERS-MIB",
    **{"ciscoSibuManagersMIB": ciscoSibuManagersMIB,
       "ciscoSibuManagersMIBObjects": ciscoSibuManagersMIBObjects,
       "cmIpConfig": cmIpConfig,
       "cmIpConfigMethod": cmIpConfigMethod,
       "cmIpConfigAddress": cmIpConfigAddress,
       "cmIpConfigSubnetMask": cmIpConfigSubnetMask,
       "cmIpConfigDefaultGateway": cmIpConfigDefaultGateway,
       "cmConsoleConfig": cmConsoleConfig,
       "cmConsoleCLIInactiveTimeout": cmConsoleCLIInactiveTimeout,
       "cmConsoleCLIPasswordMaxAttempts": cmConsoleCLIPasswordMaxAttempts,
       "cmConsoleCLISilentTime": cmConsoleCLISilentTime,
       "cmConsoleWebAdminState": cmConsoleWebAdminState,
       "cmConsoleWebHttpPort": cmConsoleWebHttpPort,
       "cmSnmpSetManager": cmSnmpSetManager,
       "cmSnmpSetManagerTable": cmSnmpSetManagerTable,
       "cmSnmpSetManagerEntry": cmSnmpSetManagerEntry,
       "cmSnmpSetManagerAddr": cmSnmpSetManagerAddr,
       "cmSnmpSetManagerRowStatus": cmSnmpSetManagerRowStatus,
       "cmSnmpTrapManager": cmSnmpTrapManager,
       "cmSnmpTrapManagerTable": cmSnmpTrapManagerTable,
       "cmSnmpTrapManagerEntry": cmSnmpTrapManagerEntry,
       "cmSnmpTrapManagerAddr": cmSnmpTrapManagerAddr,
       "cmSnmpTrapManagerCommunity": cmSnmpTrapManagerCommunity,
       "cmSnmpTrapManagerRowStatus": cmSnmpTrapManagerRowStatus,
       "ciscoSibuManagersNotifications": ciscoSibuManagersNotifications,
       "ciscoSibuManagersNotificationsPrefix": ciscoSibuManagersNotificationsPrefix,
       "ciscoSibuManagersConsoleLogonIntruder": ciscoSibuManagersConsoleLogonIntruder,
       "ciscoSibuManagersMIBComformance": ciscoSibuManagersMIBComformance,
       "ciscoSibuManagersMIBCompliances": ciscoSibuManagersMIBCompliances,
       "ciscoSibuManagersCompliance": ciscoSibuManagersCompliance,
       "ciscoSibuManagersMIBGroups": ciscoSibuManagersMIBGroups,
       "ciscoSibuManagersIpConfigGroup": ciscoSibuManagersIpConfigGroup,
       "ciscoSibuManagersCLIConsoleGroup": ciscoSibuManagersCLIConsoleGroup,
       "ciscoSibuManagersWebConsoleGroup": ciscoSibuManagersWebConsoleGroup,
       "ciscoSibuManagersSnmpSetManagerGroup": ciscoSibuManagersSnmpSetManagerGroup,
       "ciscoSibuManagersSnmpTrapManagerGroup": ciscoSibuManagersSnmpTrapManagerGroup}
)
