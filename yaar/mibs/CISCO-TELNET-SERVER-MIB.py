# SNMP MIB module (CISCO-TELNET-SERVER-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TELNET-SERVER-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:23 2026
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
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoTelnetServerMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 630)
)
if mibBuilder.loadTexts:
    ciscoTelnetServerMIB.setRevisions(
        ("2007-05-08 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoTelnetServerMIB.setLastUpdated("200705080000Z")
if mibBuilder.loadTexts:
    ciscoTelnetServerMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTelnetServerMIB.setContactInfo("Cisco Systems Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-san@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTelnetServerMIB.setDescription("MIB module for displaying and configuring Telnet related features in a device. Telnet is a program to log into another computer over a network, to execute commands in a remote machine.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoTelnetServerMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTelnetServerMIBNotifs = _CiscoTelnetServerMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 0)
)
_CiscoTelnetServerMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTelnetServerMIBObjects = _CiscoTelnetServerMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1)
)
_CiscoTelnetServerConfigObjects_ObjectIdentity = ObjectIdentity
ciscoTelnetServerConfigObjects = _CiscoTelnetServerConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 1)
)
_CtsTelnetActivation_Type = TruthValue
_CtsTelnetActivation_Object = MibScalar
ctsTelnetActivation = _CtsTelnetActivation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 1, 1),
    _CtsTelnetActivation_Type()
)
ctsTelnetActivation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsTelnetActivation.setStatus("current")
if mibBuilder.loadTexts:
    ctsTelnetActivation.setDescription("This object specifies whether the Telnet access service on the device is enabled.")
_CtsSessionEndedNotifEnable_Type = TruthValue
_CtsSessionEndedNotifEnable_Object = MibScalar
ctsSessionEndedNotifEnable = _CtsSessionEndedNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 1, 2),
    _CtsSessionEndedNotifEnable_Type()
)
ctsSessionEndedNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSessionEndedNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionEndedNotifEnable.setDescription("This object controls whether the system produces ctsSessionEnded notifications. A 'false' value will prevent ctsSessionEnded notifications from being generated by this system.")
_CtsSessionStartedNotifEnable_Type = TruthValue
_CtsSessionStartedNotifEnable_Object = MibScalar
ctsSessionStartedNotifEnable = _CtsSessionStartedNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 1, 3),
    _CtsSessionStartedNotifEnable_Type()
)
ctsSessionStartedNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSessionStartedNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionStartedNotifEnable.setDescription("This object controls whether the system produces ctsSessionStarted notifications. A 'false' value will prevent ctsSessionStarted notifications from being generated by this system.")
_CtsSessionDeniedNotifEnable_Type = TruthValue
_CtsSessionDeniedNotifEnable_Object = MibScalar
ctsSessionDeniedNotifEnable = _CtsSessionDeniedNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 1, 4),
    _CtsSessionDeniedNotifEnable_Type()
)
ctsSessionDeniedNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsSessionDeniedNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionDeniedNotifEnable.setDescription("This object controls whether the system produces ctsSessionDenied notifications. A 'false' value will prevent ctsSessionDenied notifications from being generated by this system.")
_CtsSessionFailureNotifEnable_Type = TruthValue
_CtsSessionFailureNotifEnable_Object = MibScalar
ctsSessionFailureNotifEnable = _CtsSessionFailureNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 1, 5),
    _CtsSessionFailureNotifEnable_Type()
)
ctsSessionFailureNotifEnable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsSessionFailureNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionFailureNotifEnable.setDescription("This object controls whether the system produces ctsSessionLoginFailure notifications. A 'false' value will prevent ctsSessionLoginFailure notifications from being generated by this system.")
_CiscoTelnetServerStatusObjects_ObjectIdentity = ObjectIdentity
ciscoTelnetServerStatusObjects = _CiscoTelnetServerStatusObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2)
)
_CtsSessionsTable_Object = MibTable
ctsSessionsTable = _CtsSessionsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ctsSessionsTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionsTable.setDescription("This table provides data for each telnet session on an entity capable of running telnet server.")
_CtsSessionsEntry_Object = MibTableRow
ctsSessionsEntry = _CtsSessionsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1, 1)
)
ctsSessionsEntry.setIndexNames(
    (0, "CISCO-TELNET-SERVER-MIB", "ctsSessionID"),
)
if mibBuilder.loadTexts:
    ctsSessionsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionsEntry.setDescription("An entry (conceptual row) in the ctsSessionsTable. This entry lists the data for the telnet session on the entity running the telnet server. An entry in the ctsSessionTable, that provides detailed information about all the existing telnet sessions on the device. An entry will be created for every telnet session established on the device. The entry will be removed upon termination of the telnet session.")
_CtsSessionID_Type = Unsigned32
_CtsSessionID_Object = MibTableColumn
ctsSessionID = _CtsSessionID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1, 1, 1),
    _CtsSessionID_Type()
)
ctsSessionID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsSessionID.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionID.setDescription("An arbitrary index that uniquely identifies a Telnet Session.")
_CtsSessionDescription_Type = SnmpAdminString
_CtsSessionDescription_Object = MibTableColumn
ctsSessionDescription = _CtsSessionDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1, 1, 2),
    _CtsSessionDescription_Type()
)
ctsSessionDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsSessionDescription.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionDescription.setDescription("Human readable description about the session.")
_CtsSessionClientAddressType_Type = InetAddressType
_CtsSessionClientAddressType_Object = MibTableColumn
ctsSessionClientAddressType = _CtsSessionClientAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1, 1, 3),
    _CtsSessionClientAddressType_Type()
)
ctsSessionClientAddressType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsSessionClientAddressType.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionClientAddressType.setDescription("The type of Internet address of the client that requested this session.")
_CtsSessionsClientAddress_Type = InetAddress
_CtsSessionsClientAddress_Object = MibTableColumn
ctsSessionsClientAddress = _CtsSessionsClientAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1, 1, 4),
    _CtsSessionsClientAddress_Type()
)
ctsSessionsClientAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsSessionsClientAddress.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionsClientAddress.setDescription("The Internet address of the client that requested this session. The type of this address is determined by the value of the ctsSessionClientAddressType object.")
_CtsSessionPID_Type = Unsigned32
_CtsSessionPID_Object = MibTableColumn
ctsSessionPID = _CtsSessionPID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1, 1, 5),
    _CtsSessionPID_Type()
)
ctsSessionPID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsSessionPID.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionPID.setDescription("The object indicates the process ID of the process serving this telnet session on the device.")
_CtsSessionUserID_Type = SnmpAdminString
_CtsSessionUserID_Object = MibTableColumn
ctsSessionUserID = _CtsSessionUserID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1, 1, 6),
    _CtsSessionUserID_Type()
)
ctsSessionUserID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsSessionUserID.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionUserID.setDescription("The object indicates user name associated with this telnet session.")
_CtsSessionTcpPort_Type = InetPortNumber
_CtsSessionTcpPort_Object = MibTableColumn
ctsSessionTcpPort = _CtsSessionTcpPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 1, 2, 1, 1, 7),
    _CtsSessionTcpPort_Type()
)
ctsSessionTcpPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsSessionTcpPort.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionTcpPort.setDescription("The TCP source port number of the remote client.")
_CiscoTelnetServerMIBConform_ObjectIdentity = ObjectIdentity
ciscoTelnetServerMIBConform = _CiscoTelnetServerMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 2)
)
_CiscoTelnetServerMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTelnetServerMIBCompliances = _CiscoTelnetServerMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 2, 1)
)
_CiscoTelnetServerMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTelnetServerMIBGroups = _CiscoTelnetServerMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 2, 2)
)

# Managed Objects groups

ctsMIBSessionsObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 2, 2, 1)
)
ctsMIBSessionsObjectGroup.setObjects(
      *(("CISCO-TELNET-SERVER-MIB", "ctsSessionDescription"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionClientAddressType"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionsClientAddress"),
        ("CISCO-TELNET-SERVER-MIB", "ctsTelnetActivation"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionPID"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionUserID"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionTcpPort"))
)
if mibBuilder.loadTexts:
    ctsMIBSessionsObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsMIBSessionsObjectGroup.setDescription("This group of objects maintains informative data for each Telnet session on a device that runs Telnet Server.")

ctsSessionNotifsControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 2, 2, 3)
)
ctsSessionNotifsControlGroup.setObjects(
      *(("CISCO-TELNET-SERVER-MIB", "ctsSessionEndedNotifEnable"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionStartedNotifEnable"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionDeniedNotifEnable"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionFailureNotifEnable"))
)
if mibBuilder.loadTexts:
    ctsSessionNotifsControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ctsSessionNotifsControlGroup.setDescription("A collection of objects providing configuration information applicable to all session notifications.")


# Notification objects

ctsSessionEnded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 0, 1)
)
ctsSessionEnded.setObjects(
      *(("CISCO-TELNET-SERVER-MIB", "ctsSessionClientAddressType"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionsClientAddress"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionUserID"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionTcpPort"))
)
if mibBuilder.loadTexts:
    ctsSessionEnded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsSessionEnded.setDescription("This notification signifies that the agent entity has detected end of a telnet session.")

ctsSessionStarted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 0, 2)
)
ctsSessionStarted.setObjects(
      *(("CISCO-TELNET-SERVER-MIB", "ctsSessionClientAddressType"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionsClientAddress"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionUserID"))
)
if mibBuilder.loadTexts:
    ctsSessionStarted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsSessionStarted.setDescription("This notification is sent when the agent entity has accepted a new telnet session.")

ctsSessionDenied = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 0, 3)
)
ctsSessionDenied.setObjects(
      *(("CISCO-TELNET-SERVER-MIB", "ctsSessionClientAddressType"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionsClientAddress"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionTcpPort"))
)
if mibBuilder.loadTexts:
    ctsSessionDenied.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsSessionDenied.setDescription("This notification signifies that the agent has refused a telnet session.")

ctsSessionLoginFailure = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 0, 4)
)
ctsSessionLoginFailure.setObjects(
      *(("CISCO-TELNET-SERVER-MIB", "ctsSessionClientAddressType"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionsClientAddress"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionUserID"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionTcpPort"))
)
if mibBuilder.loadTexts:
    ctsSessionLoginFailure.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsSessionLoginFailure.setDescription("This notification is sent when the agent entity has detected attempt to login with wrong credentials.")


# Notifications groups

ctsMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 2, 2, 2)
)
ctsMIBNotificationGroup.setObjects(
      *(("CISCO-TELNET-SERVER-MIB", "ctsSessionEnded"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionStarted"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionDenied"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionLoginFailure"))
)
if mibBuilder.loadTexts:
    ctsMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsMIBNotificationGroup.setDescription("This group contains notifications for this MIB.")


# Agent capabilities


# Module compliance

ciscoTelnetServerMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 630, 2, 1, 1)
)
ciscoTelnetServerMIBCompliance.setObjects(
      *(("CISCO-TELNET-SERVER-MIB", "ctsMIBSessionsObjectGroup"),
        ("CISCO-TELNET-SERVER-MIB", "ctsMIBNotificationGroup"),
        ("CISCO-TELNET-SERVER-MIB", "ctsSessionNotifsControlGroup"))
)
if mibBuilder.loadTexts:
    ciscoTelnetServerMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTelnetServerMIBCompliance.setDescription("The compliance statement for SNMP Agents which implement this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TELNET-SERVER-MIB",
    **{"ciscoTelnetServerMIB": ciscoTelnetServerMIB,
       "ciscoTelnetServerMIBNotifs": ciscoTelnetServerMIBNotifs,
       "ctsSessionEnded": ctsSessionEnded,
       "ctsSessionStarted": ctsSessionStarted,
       "ctsSessionDenied": ctsSessionDenied,
       "ctsSessionLoginFailure": ctsSessionLoginFailure,
       "ciscoTelnetServerMIBObjects": ciscoTelnetServerMIBObjects,
       "ciscoTelnetServerConfigObjects": ciscoTelnetServerConfigObjects,
       "ctsTelnetActivation": ctsTelnetActivation,
       "ctsSessionEndedNotifEnable": ctsSessionEndedNotifEnable,
       "ctsSessionStartedNotifEnable": ctsSessionStartedNotifEnable,
       "ctsSessionDeniedNotifEnable": ctsSessionDeniedNotifEnable,
       "ctsSessionFailureNotifEnable": ctsSessionFailureNotifEnable,
       "ciscoTelnetServerStatusObjects": ciscoTelnetServerStatusObjects,
       "ctsSessionsTable": ctsSessionsTable,
       "ctsSessionsEntry": ctsSessionsEntry,
       "ctsSessionID": ctsSessionID,
       "ctsSessionDescription": ctsSessionDescription,
       "ctsSessionClientAddressType": ctsSessionClientAddressType,
       "ctsSessionsClientAddress": ctsSessionsClientAddress,
       "ctsSessionPID": ctsSessionPID,
       "ctsSessionUserID": ctsSessionUserID,
       "ctsSessionTcpPort": ctsSessionTcpPort,
       "ciscoTelnetServerMIBConform": ciscoTelnetServerMIBConform,
       "ciscoTelnetServerMIBCompliances": ciscoTelnetServerMIBCompliances,
       "ciscoTelnetServerMIBCompliance": ciscoTelnetServerMIBCompliance,
       "ciscoTelnetServerMIBGroups": ciscoTelnetServerMIBGroups,
       "ctsMIBSessionsObjectGroup": ctsMIBSessionsObjectGroup,
       "ctsMIBNotificationGroup": ctsMIBNotificationGroup,
       "ctsSessionNotifsControlGroup": ctsSessionNotifsControlGroup}
)
