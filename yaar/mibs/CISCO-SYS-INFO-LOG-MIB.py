# SNMP MIB module (CISCO-SYS-INFO-LOG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SYS-INFO-LOG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:07:57 2026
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

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoSysInfoLogMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330)
)
if mibBuilder.loadTexts:
    ciscoSysInfoLogMIB.setRevisions(
        ("2005-08-12 10:00",
         "2003-01-24 10:00")
    )
if mibBuilder.loadTexts:
    ciscoSysInfoLogMIB.setLastUpdated("200508121000Z")
if mibBuilder.loadTexts:
    ciscoSysInfoLogMIB.setOrganization("Cisco System, Inc.")
if mibBuilder.loadTexts:
    ciscoSysInfoLogMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSysInfoLogMIB.setDescription("This MIB provides the configuration of System Information Logging feature, which allows a certain number of commands to be executed periodically via command line interface, and stores the result into a file on a configured server.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSysInfoLogMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoSysInfoLogMIBNotifs = _CiscoSysInfoLogMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 0)
)
_CiscoSysInfoLogMIBObjects_ObjectIdentity = ObjectIdentity
ciscoSysInfoLogMIBObjects = _CiscoSysInfoLogMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1)
)
_CsilGlobalConfig_ObjectIdentity = ObjectIdentity
csilGlobalConfig = _CsilGlobalConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 1)
)
_CsilSysInfoLogEnabled_Type = TruthValue
_CsilSysInfoLogEnabled_Object = MibScalar
csilSysInfoLogEnabled = _CsilSysInfoLogEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 1, 1),
    _CsilSysInfoLogEnabled_Type()
)
csilSysInfoLogEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csilSysInfoLogEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csilSysInfoLogEnabled.setDescription("Specifies whether System Information Logging has been enabled in the system or not.")
_CsilSysInfoLogNotifEnabled_Type = TruthValue
_CsilSysInfoLogNotifEnabled_Object = MibScalar
csilSysInfoLogNotifEnabled = _CsilSysInfoLogNotifEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 1, 2),
    _CsilSysInfoLogNotifEnabled_Type()
)
csilSysInfoLogNotifEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csilSysInfoLogNotifEnabled.setStatus("current")
if mibBuilder.loadTexts:
    csilSysInfoLogNotifEnabled.setDescription("This object controls whether notifications will be generated by system logging process or not.")
_CsilServerConfig_ObjectIdentity = ObjectIdentity
csilServerConfig = _CsilServerConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2)
)


class _CsilMaxServerAllowed_Type(Unsigned32):
    """Custom type csilMaxServerAllowed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CsilMaxServerAllowed_Type.__name__ = "Unsigned32"
_CsilMaxServerAllowed_Object = MibScalar
csilMaxServerAllowed = _CsilMaxServerAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 1),
    _CsilMaxServerAllowed_Type()
)
csilMaxServerAllowed.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csilMaxServerAllowed.setStatus("current")
if mibBuilder.loadTexts:
    csilMaxServerAllowed.setUnits("servers")
if mibBuilder.loadTexts:
    csilMaxServerAllowed.setDescription("Specifies the maximum number of entries that can be configured in csilServerTable. A value of zero indicates no limit on the numbers of entries in the csilServerTable.")
_CsilMaxProfilePerServerAllowed_Type = Unsigned32
_CsilMaxProfilePerServerAllowed_Object = MibScalar
csilMaxProfilePerServerAllowed = _CsilMaxProfilePerServerAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 2),
    _CsilMaxProfilePerServerAllowed_Type()
)
csilMaxProfilePerServerAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csilMaxProfilePerServerAllowed.setStatus("current")
if mibBuilder.loadTexts:
    csilMaxProfilePerServerAllowed.setUnits("profiles")
if mibBuilder.loadTexts:
    csilMaxProfilePerServerAllowed.setDescription("Indicates the maximum number of command profiles allowed to configure for a logging server. A profile defines a set of commands that will be used for system information logging purpose.")
_CsilServerTable_Object = MibTable
csilServerTable = _CsilServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3)
)
if mibBuilder.loadTexts:
    csilServerTable.setStatus("current")
if mibBuilder.loadTexts:
    csilServerTable.setDescription("A table of servers used to keep the data files for System Information Logging purpose.")
_CsilServerEntry_Object = MibTableRow
csilServerEntry = _CsilServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1)
)
csilServerEntry.setIndexNames(
    (0, "CISCO-SYS-INFO-LOG-MIB", "csilServerIndex"),
)
if mibBuilder.loadTexts:
    csilServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    csilServerEntry.setDescription("Information about a server to keep the data file for System Information Logging purpose. Entries in this table can be created or deleted using csilServerRowStatus object.")
_CsilServerIndex_Type = Unsigned32
_CsilServerIndex_Object = MibTableColumn
csilServerIndex = _CsilServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 1),
    _CsilServerIndex_Type()
)
csilServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csilServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    csilServerIndex.setDescription("An arbitrary index assigned by the NMS to identify the entry. Maximum value of this object is limited by the value of csilMaxServerAllowed.")
_CsilServerAddressType_Type = InetAddressType
_CsilServerAddressType_Object = MibTableColumn
csilServerAddressType = _CsilServerAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 2),
    _CsilServerAddressType_Type()
)
csilServerAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilServerAddressType.setStatus("current")
if mibBuilder.loadTexts:
    csilServerAddressType.setDescription("Specifies the type of address used to determine the address of the server to be used for logging system information.")
_CsilServerAddress_Type = InetAddress
_CsilServerAddress_Object = MibTableColumn
csilServerAddress = _CsilServerAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 3),
    _CsilServerAddress_Type()
)
csilServerAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilServerAddress.setStatus("current")
if mibBuilder.loadTexts:
    csilServerAddress.setDescription("Specifies the address of the remote host used for logging system information.")
_CsilServerProfileIndex_Type = Unsigned32
_CsilServerProfileIndex_Object = MibTableColumn
csilServerProfileIndex = _CsilServerProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 4),
    _CsilServerProfileIndex_Type()
)
csilServerProfileIndex.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilServerProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    csilServerProfileIndex.setDescription("Specifies the profile assigned to this server. A profile is a set of specific commands defined in csilCommandConfigTable, which will be executed in the period specified by the object csilServerInterval for logging system information to the server.")


class _CsilServerProtocol_Type(Integer32):
    """Custom type csilServerProtocol based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("tftp", 1),
          ("rcp", 2),
          ("ftp", 3))
    )


_CsilServerProtocol_Type.__name__ = "Integer32"
_CsilServerProtocol_Object = MibTableColumn
csilServerProtocol = _CsilServerProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 5),
    _CsilServerProtocol_Type()
)
csilServerProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilServerProtocol.setStatus("current")
if mibBuilder.loadTexts:
    csilServerProtocol.setDescription("Specifies the file transfer protocol to be used for logging system information. - tftp(1): indicates that tftp is used for logging system information. - rcp(2): indicates that rcp is used for logging system information. - ftp(3): indicates that ftp is used for logging system information.")


class _CsilServerRcpUserName_Type(SnmpAdminString):
    """Custom type csilServerRcpUserName based on SnmpAdminString"""
    defaultValue = OctetString("")


_CsilServerRcpUserName_Type.__name__ = "SnmpAdminString"
_CsilServerRcpUserName_Object = MibTableColumn
csilServerRcpUserName = _CsilServerRcpUserName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 6),
    _CsilServerRcpUserName_Type()
)
csilServerRcpUserName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilServerRcpUserName.setStatus("current")
if mibBuilder.loadTexts:
    csilServerRcpUserName.setDescription("Specifies the remote user name used to download system information via RCP protocol. This object must be set when csilServerProtocol is set to rcp(2). This object will have no effect for protocols other than RCP.")


class _CsilServerInterval_Type(Unsigned32):
    """Custom type csilServerInterval based on Unsigned32"""
    defaultValue = 1440


_CsilServerInterval_Type.__name__ = "Unsigned32"
_CsilServerInterval_Object = MibTableColumn
csilServerInterval = _CsilServerInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 7),
    _CsilServerInterval_Type()
)
csilServerInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilServerInterval.setStatus("current")
if mibBuilder.loadTexts:
    csilServerInterval.setUnits("minutes")
if mibBuilder.loadTexts:
    csilServerInterval.setDescription("A period of time, measured in unit of minutes. This object specifies how often the command set is executed for logging system information.")
_CsilServerLoggingFileName_Type = SnmpAdminString
_CsilServerLoggingFileName_Object = MibTableColumn
csilServerLoggingFileName = _CsilServerLoggingFileName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 8),
    _CsilServerLoggingFileName_Type()
)
csilServerLoggingFileName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilServerLoggingFileName.setStatus("current")
if mibBuilder.loadTexts:
    csilServerLoggingFileName.setDescription("Specifies the file name used for logging system information.")


class _CsilServerLastStatus_Type(Integer32):
    """Custom type csilServerLastStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("noLogFile", 2),
          ("noCommand", 3),
          ("linkBlock", 4),
          ("authError", 5),
          ("addrError", 6),
          ("copying", 7),
          ("writeError", 8),
          ("success", 9),
          ("ftpError", 10))
    )


_CsilServerLastStatus_Type.__name__ = "Integer32"
_CsilServerLastStatus_Object = MibTableColumn
csilServerLastStatus = _CsilServerLastStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 9),
    _CsilServerLastStatus_Type()
)
csilServerLastStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    csilServerLastStatus.setStatus("current")
if mibBuilder.loadTexts:
    csilServerLastStatus.setDescription("Indicates the status of the last system information logging process into the server. - none(1): initial state. No process has been started. - noLogFile(2): there is no log file has been configured. - noCommand(3): there is no command has been configured. - linkBlock(4): another process might have taken the rcp or tftp connection at the time the interval is due. - authError(5): authentication failed. - addrError(6): an error occurs due to the destination address is not reachable. - copying(7) : logging process to destination server is in progress. - writeError(8): an error occurs while copying logging information to the server. - success(9): logging process completed successfully. - ftpError(10): an error occurs during ftp operation.")
_CsilServerRowStatus_Type = RowStatus
_CsilServerRowStatus_Object = MibTableColumn
csilServerRowStatus = _CsilServerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 2, 3, 1, 10),
    _CsilServerRowStatus_Type()
)
csilServerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilServerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    csilServerRowStatus.setDescription("This object is used to manage the creation, modification and deletion of rows in the table. Except of csilServerRcpUserName, all other objects need to be set before csilServerRowStatus can be set to 'active'. When this object is set to be 'active', the entry can not be modified.")
_CsilCommandConfig_ObjectIdentity = ObjectIdentity
csilCommandConfig = _CsilCommandConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3)
)
_CsilMaxCommandPerProfile_Type = Unsigned32
_CsilMaxCommandPerProfile_Object = MibScalar
csilMaxCommandPerProfile = _CsilMaxCommandPerProfile_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3, 1),
    _CsilMaxCommandPerProfile_Type()
)
csilMaxCommandPerProfile.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    csilMaxCommandPerProfile.setStatus("current")
if mibBuilder.loadTexts:
    csilMaxCommandPerProfile.setDescription("Specifies the maximum commands allowed in a profile. A value of zero indicates no limitation on the number of commands allowed in a profile.")
_CsilCommandsTable_Object = MibTable
csilCommandsTable = _CsilCommandsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3, 2)
)
if mibBuilder.loadTexts:
    csilCommandsTable.setStatus("current")
if mibBuilder.loadTexts:
    csilCommandsTable.setDescription("A table of commands for System Information Logging purpose.")
_CsilCommandsEntry_Object = MibTableRow
csilCommandsEntry = _CsilCommandsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3, 2, 1)
)
csilCommandsEntry.setIndexNames(
    (0, "CISCO-SYS-INFO-LOG-MIB", "csilCommandProfileIndex"),
    (0, "CISCO-SYS-INFO-LOG-MIB", "csilCommandIndex"),
)
if mibBuilder.loadTexts:
    csilCommandsEntry.setStatus("current")
if mibBuilder.loadTexts:
    csilCommandsEntry.setDescription("An entry contains the command logging information regarding a profile and a command index combination. Entries in this table can be created or deleted using csilCommandStatus object.")
_CsilCommandProfileIndex_Type = Unsigned32
_CsilCommandProfileIndex_Object = MibTableColumn
csilCommandProfileIndex = _CsilCommandProfileIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3, 2, 1, 1),
    _CsilCommandProfileIndex_Type()
)
csilCommandProfileIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csilCommandProfileIndex.setStatus("current")
if mibBuilder.loadTexts:
    csilCommandProfileIndex.setDescription("An arbitrary index assigned by NMS to uniquely identify a profile. A profile contains a set of commands that will be executed periodically for the purpose of logging system information.")
_CsilCommandIndex_Type = Unsigned32
_CsilCommandIndex_Object = MibTableColumn
csilCommandIndex = _CsilCommandIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3, 2, 1, 2),
    _CsilCommandIndex_Type()
)
csilCommandIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    csilCommandIndex.setStatus("current")
if mibBuilder.loadTexts:
    csilCommandIndex.setDescription("An arbitrary index assigned by NMS, which is combined with the value of csilCommandProfileIndex object to uniquely identify an entry.")


class _CsilCommandString_Type(SnmpAdminString):
    """Custom type csilCommandString based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CsilCommandString_Type.__name__ = "SnmpAdminString"
_CsilCommandString_Object = MibTableColumn
csilCommandString = _CsilCommandString_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3, 2, 1, 3),
    _CsilCommandString_Type()
)
csilCommandString.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilCommandString.setStatus("current")
if mibBuilder.loadTexts:
    csilCommandString.setDescription("Specifies the command to be executed.")
_CsilCommandExecOrder_Type = Unsigned32
_CsilCommandExecOrder_Object = MibTableColumn
csilCommandExecOrder = _CsilCommandExecOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3, 2, 1, 4),
    _CsilCommandExecOrder_Type()
)
csilCommandExecOrder.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilCommandExecOrder.setStatus("current")
if mibBuilder.loadTexts:
    csilCommandExecOrder.setDescription("Specifies the order in which the command specified in the object csilCommandLog will be executed periodically for loging system information. Value of this object need not to be consistent as it can be changed during the configuration of the command set. Execution order of commands in the lower part of the list will be moved up or pushed down when a command is removed from or inserted to a position in the middle of the list, respectively. For example, there is a list of three commands 'show A', 'show B' and 'show C' with the execution orders as 1, 2 and 3 respectively. If 'show B' is removed from the list, the execution order of 'show C' will be changed from 3 to 2. If 'show D' is added to the list with the execution order as 2, the execution order of 'show B' and 'show C' will be changed to 3 and 4, respectively. Execution order of new commands appended to the list must be continuous with the execution order of the last existing command on the list, otherwise it will be rejected.")
_CsilCommandStatus_Type = RowStatus
_CsilCommandStatus_Object = MibTableColumn
csilCommandStatus = _CsilCommandStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 1, 3, 2, 1, 5),
    _CsilCommandStatus_Type()
)
csilCommandStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    csilCommandStatus.setStatus("current")
if mibBuilder.loadTexts:
    csilCommandStatus.setDescription("This object is used to manage the creation, modification and deletion of rows in this table. Value of this object can be set to 'active' only when value of other columns have been assigned. The entry may not be modified when value of this object is 'active'.")
_CiscoSysInfoLogMIBConform_ObjectIdentity = ObjectIdentity
ciscoSysInfoLogMIBConform = _CiscoSysInfoLogMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2)
)
_CiscoSysInfoLogMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoSysInfoLogMIBCompliances = _CiscoSysInfoLogMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2, 1)
)
_CiscoSysInfoLogMIBGroups_ObjectIdentity = ObjectIdentity
ciscoSysInfoLogMIBGroups = _CiscoSysInfoLogMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2, 2)
)

# Managed Objects groups

csilGlobalConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2, 2, 1)
)
csilGlobalConfigGroup.setObjects(
    ("CISCO-SYS-INFO-LOG-MIB", "csilSysInfoLogEnabled")
)
if mibBuilder.loadTexts:
    csilGlobalConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    csilGlobalConfigGroup.setDescription("A collection of objects that provides the global configuration for logging system information.")

csilServerConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2, 2, 2)
)
csilServerConfigGroup.setObjects(
      *(("CISCO-SYS-INFO-LOG-MIB", "csilMaxServerAllowed"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilMaxProfilePerServerAllowed"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerAddress"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerAddressType"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerProfileIndex"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerProtocol"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerInterval"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerLoggingFileName"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerRcpUserName"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerLastStatus"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerRowStatus"))
)
if mibBuilder.loadTexts:
    csilServerConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    csilServerConfigGroup.setDescription("A collection of objects that provides the status and control of logging servers.")

csilCommandConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2, 2, 3)
)
csilCommandConfigGroup.setObjects(
      *(("CISCO-SYS-INFO-LOG-MIB", "csilMaxCommandPerProfile"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilCommandString"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilCommandExecOrder"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilCommandStatus"))
)
if mibBuilder.loadTexts:
    csilCommandConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    csilCommandConfigGroup.setDescription("A collection of objects that provides the status and control of commands used for logging system information.")

csilNotifControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2, 2, 4)
)
csilNotifControlGroup.setObjects(
    ("CISCO-SYS-INFO-LOG-MIB", "csilSysInfoLogNotifEnabled")
)
if mibBuilder.loadTexts:
    csilNotifControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    csilNotifControlGroup.setDescription("A collection of objects that provides the status and control of logging process notifications.")


# Notification objects

csilLoggingFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 0, 1)
)
csilLoggingFailNotif.setObjects(
    ("CISCO-SYS-INFO-LOG-MIB", "csilServerLastStatus")
)
if mibBuilder.loadTexts:
    csilLoggingFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csilLoggingFailNotif.setDescription("A csilLoggingFailNotif is sent for an unsuccessful system information logging process, specifically when value of csilServerLastStatus is changed to any one of the failure states (2, 3, 4, 5, 6 and 8).")


# Notifications groups

csilLoggingFailNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2, 2, 5)
)
csilLoggingFailNotifGroup.setObjects(
    ("CISCO-SYS-INFO-LOG-MIB", "csilLoggingFailNotif")
)
if mibBuilder.loadTexts:
    csilLoggingFailNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    csilLoggingFailNotifGroup.setDescription("A collection of notifications for supporting system information logging feature.")


# Agent capabilities


# Module compliance

ciscoSysInfoLogMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 330, 2, 1, 1)
)
ciscoSysInfoLogMIBCompliance.setObjects(
      *(("CISCO-SYS-INFO-LOG-MIB", "csilGlobalConfigGroup"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilServerConfigGroup"),
        ("CISCO-SYS-INFO-LOG-MIB", "csilCommandConfigGroup"))
)
if mibBuilder.loadTexts:
    ciscoSysInfoLogMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSysInfoLogMIBCompliance.setDescription("The compliance statement for agents which implement CISCO-SYS-INFO-LOG-MIB. OBJECT csilMaxServerAllowed SYNTAX Unsigned32(1) ACCESS-TYPE read-only DESCRIPTION An implementation is only required to support one logging server. OBJECT csilServerAddressType SYNTAX InetAddressType (ipv4(1)) DESCRIPTION An implementation is only required to support IPv4 addresses. OBJECT csilMaxCommandPerProfile SYNTAX Unsigned32(15) ACCESS-TYPE read-only DESCRIPTION An implementation is only required to support maximum 15 commands in a profile. OBJECT csilCommandString SYNTAX SnmpAdminString (SIZE (1..48)) DESCRIPTION An implementation is only required to support commands not having more than 48 characters.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SYS-INFO-LOG-MIB",
    **{"ciscoSysInfoLogMIB": ciscoSysInfoLogMIB,
       "ciscoSysInfoLogMIBNotifs": ciscoSysInfoLogMIBNotifs,
       "csilLoggingFailNotif": csilLoggingFailNotif,
       "ciscoSysInfoLogMIBObjects": ciscoSysInfoLogMIBObjects,
       "csilGlobalConfig": csilGlobalConfig,
       "csilSysInfoLogEnabled": csilSysInfoLogEnabled,
       "csilSysInfoLogNotifEnabled": csilSysInfoLogNotifEnabled,
       "csilServerConfig": csilServerConfig,
       "csilMaxServerAllowed": csilMaxServerAllowed,
       "csilMaxProfilePerServerAllowed": csilMaxProfilePerServerAllowed,
       "csilServerTable": csilServerTable,
       "csilServerEntry": csilServerEntry,
       "csilServerIndex": csilServerIndex,
       "csilServerAddressType": csilServerAddressType,
       "csilServerAddress": csilServerAddress,
       "csilServerProfileIndex": csilServerProfileIndex,
       "csilServerProtocol": csilServerProtocol,
       "csilServerRcpUserName": csilServerRcpUserName,
       "csilServerInterval": csilServerInterval,
       "csilServerLoggingFileName": csilServerLoggingFileName,
       "csilServerLastStatus": csilServerLastStatus,
       "csilServerRowStatus": csilServerRowStatus,
       "csilCommandConfig": csilCommandConfig,
       "csilMaxCommandPerProfile": csilMaxCommandPerProfile,
       "csilCommandsTable": csilCommandsTable,
       "csilCommandsEntry": csilCommandsEntry,
       "csilCommandProfileIndex": csilCommandProfileIndex,
       "csilCommandIndex": csilCommandIndex,
       "csilCommandString": csilCommandString,
       "csilCommandExecOrder": csilCommandExecOrder,
       "csilCommandStatus": csilCommandStatus,
       "ciscoSysInfoLogMIBConform": ciscoSysInfoLogMIBConform,
       "ciscoSysInfoLogMIBCompliances": ciscoSysInfoLogMIBCompliances,
       "ciscoSysInfoLogMIBCompliance": ciscoSysInfoLogMIBCompliance,
       "ciscoSysInfoLogMIBGroups": ciscoSysInfoLogMIBGroups,
       "csilGlobalConfigGroup": csilGlobalConfigGroup,
       "csilServerConfigGroup": csilServerConfigGroup,
       "csilCommandConfigGroup": csilCommandConfigGroup,
       "csilNotifControlGroup": csilNotifControlGroup,
       "csilLoggingFailNotifGroup": csilLoggingFailNotifGroup}
)
