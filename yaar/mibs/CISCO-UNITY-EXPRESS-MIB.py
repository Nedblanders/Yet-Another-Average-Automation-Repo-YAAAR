# SNMP MIB module (CISCO-UNITY-EXPRESS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-UNITY-EXPRESS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:57 2026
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

(DateAndTime,
 DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoUnityExpressMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420)
)
if mibBuilder.loadTexts:
    ciscoUnityExpressMIB.setRevisions(
        ("2007-01-08 00:00",
         "2005-09-02 00:00")
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressMIB.setLastUpdated("200509020000Z")
if mibBuilder.loadTexts:
    ciscoUnityExpressMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoUnityExpressMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Phone: +1 800 553-NETS Email: cs-cue@cisco.com")
if mibBuilder.loadTexts:
    ciscoUnityExpressMIB.setDescription("The MIB Module for the management of the Cisco Unity Express (CUE) service. CUE is a voicemail service that runs in a Cisco router. CUE accepts connections from Cisco Call Manager Express (CCME), or from Cisco Call Manager (CCM). *** ABBREVIATIONS, ACRONYMS, AND SYMBOLS *** JTAPI - Java Telephony Application Programming Interface AVT - Administration Via Telephone MWI - Message Waiting Indicator AA - Auto Attendent SIP - Session Initiation Protocol AIM - Advanced Integration Module NM - Network Module")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoUnityExpressMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoUnityExpressMIBNotifs = _CiscoUnityExpressMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 0)
)
_CiscoUnityExpressMIBObjects_ObjectIdentity = ObjectIdentity
ciscoUnityExpressMIBObjects = _CiscoUnityExpressMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1)
)
_CueSystem_ObjectIdentity = ObjectIdentity
cueSystem = _CueSystem_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1)
)
_CueSystemControl_ObjectIdentity = ObjectIdentity
cueSystemControl = _CueSystemControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 1)
)
_CueShutdownRequest_Type = TruthValue
_CueShutdownRequest_Object = MibScalar
cueShutdownRequest = _CueShutdownRequest_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 1, 1),
    _CueShutdownRequest_Type()
)
cueShutdownRequest.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cueShutdownRequest.setStatus("current")
if mibBuilder.loadTexts:
    cueShutdownRequest.setDescription("Shutdown all applications and halt the system.")
_CueSystemScalars_ObjectIdentity = ObjectIdentity
cueSystemScalars = _CueSystemScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 2)
)


class _CueAVTNumber_Type(SnmpAdminString):
    """Custom type cueAVTNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 15),
    )


_CueAVTNumber_Type.__name__ = "SnmpAdminString"
_CueAVTNumber_Object = MibScalar
cueAVTNumber = _CueAVTNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 2, 1),
    _CueAVTNumber_Type()
)
cueAVTNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueAVTNumber.setStatus("current")
if mibBuilder.loadTexts:
    cueAVTNumber.setDescription("Administration Via Telephone (AVT) pilot number. AVT plays your personalized greeting when you are away and takes the message.")


class _CueVoicemailNumber_Type(SnmpAdminString):
    """Custom type cueVoicemailNumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 15),
    )


_CueVoicemailNumber_Type.__name__ = "SnmpAdminString"
_CueVoicemailNumber_Object = MibScalar
cueVoicemailNumber = _CueVoicemailNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 2, 2),
    _CueVoicemailNumber_Type()
)
cueVoicemailNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueVoicemailNumber.setStatus("current")
if mibBuilder.loadTexts:
    cueVoicemailNumber.setDescription("Voicemail pilot number. This is used to play back your messages.")


class _CueAANumber_Type(SnmpAdminString):
    """Custom type cueAANumber based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 15),
    )


_CueAANumber_Type.__name__ = "SnmpAdminString"
_CueAANumber_Object = MibScalar
cueAANumber = _CueAANumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 2, 3),
    _CueAANumber_Type()
)
cueAANumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueAANumber.setStatus("current")
if mibBuilder.loadTexts:
    cueAANumber.setDescription("Auto Attendant (AA) pilot number. AA is the generic voicemail entrance to the company. (If you know your party's extension...)")


class _CueHardwareModuleType_Type(Integer32):
    """Custom type cueHardwareModuleType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("aim", 1),
          ("nm", 2),
          ("other", 3))
    )


_CueHardwareModuleType_Type.__name__ = "Integer32"
_CueHardwareModuleType_Object = MibScalar
cueHardwareModuleType = _CueHardwareModuleType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 2, 4),
    _CueHardwareModuleType_Type()
)
cueHardwareModuleType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueHardwareModuleType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cueHardwareModuleType.setDescription("Type of hardware module running this Cisco Unity Express (CUE) software. 'aim' - Advanced Integration Module (AIM). 'nm' - Network Module (NM). 'other' - This information is provided by the SNMPv2-MIB sysObjectID.")


class _CueCallControlAgentType_Type(Integer32):
    """Custom type cueCallControlAgentType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ccm", 1),
          ("ccme", 2))
    )


_CueCallControlAgentType_Type.__name__ = "Integer32"
_CueCallControlAgentType_Object = MibScalar
cueCallControlAgentType = _CueCallControlAgentType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 2, 5),
    _CueCallControlAgentType_Type()
)
cueCallControlAgentType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueCallControlAgentType.setStatus("current")
if mibBuilder.loadTexts:
    cueCallControlAgentType.setDescription("Type of call control agent delivering calls to this voicemail application. 'ccm' - Cisco Call Manager. 'ccme' - Cisco Call Manager Express.")
_CueSIPInfo_ObjectIdentity = ObjectIdentity
cueSIPInfo = _CueSIPInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 3)
)


class _CueSIPGatewayName_Type(SnmpAdminString):
    """Custom type cueSIPGatewayName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CueSIPGatewayName_Type.__name__ = "SnmpAdminString"
_CueSIPGatewayName_Object = MibScalar
cueSIPGatewayName = _CueSIPGatewayName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 3, 1),
    _CueSIPGatewayName_Type()
)
cueSIPGatewayName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueSIPGatewayName.setStatus("current")
if mibBuilder.loadTexts:
    cueSIPGatewayName.setDescription("Session Initiation Protocol (SIP) gateway hostname.")
_CueSIPGatewayIPType_Type = InetAddressType
_CueSIPGatewayIPType_Object = MibScalar
cueSIPGatewayIPType = _CueSIPGatewayIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 3, 2),
    _CueSIPGatewayIPType_Type()
)
cueSIPGatewayIPType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueSIPGatewayIPType.setStatus("current")
if mibBuilder.loadTexts:
    cueSIPGatewayIPType.setDescription("Session Initiation Protocol (SIP) gateway IP address type.")
_CueSIPGatewayIP_Type = InetAddress
_CueSIPGatewayIP_Object = MibScalar
cueSIPGatewayIP = _CueSIPGatewayIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 3, 3),
    _CueSIPGatewayIP_Type()
)
cueSIPGatewayIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueSIPGatewayIP.setStatus("current")
if mibBuilder.loadTexts:
    cueSIPGatewayIP.setDescription("Session Initiation Protocol (SIP) gateway IP address. The type of internet address is indicated by the value of cueSIPGatewayIPType.")
_CueSIPPort_Type = InetPortNumber
_CueSIPPort_Object = MibScalar
cueSIPPort = _CueSIPPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 3, 4),
    _CueSIPPort_Type()
)
cueSIPPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueSIPPort.setStatus("current")
if mibBuilder.loadTexts:
    cueSIPPort.setDescription("Session Initiation Protocol (SIP) port number.")
_CueJTAPIInfo_ObjectIdentity = ObjectIdentity
cueJTAPIInfo = _CueJTAPIInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4)
)
_CueJTAPIServerTable_Object = MibTable
cueJTAPIServerTable = _CueJTAPIServerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cueJTAPIServerTable.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPIServerTable.setDescription("List of JTAPI Servers.")
_CueJTAPIServerEntry_Object = MibTableRow
cueJTAPIServerEntry = _CueJTAPIServerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 1, 1)
)
cueJTAPIServerEntry.setIndexNames(
    (0, "CISCO-UNITY-EXPRESS-MIB", "cueJTAPIServerIndex"),
)
if mibBuilder.loadTexts:
    cueJTAPIServerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPIServerEntry.setDescription("An entry containing information about a JTAPI Server.")


class _CueJTAPIServerIndex_Type(Unsigned32):
    """Custom type cueJTAPIServerIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CueJTAPIServerIndex_Type.__name__ = "Unsigned32"
_CueJTAPIServerIndex_Object = MibTableColumn
cueJTAPIServerIndex = _CueJTAPIServerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 1, 1, 1),
    _CueJTAPIServerIndex_Type()
)
cueJTAPIServerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cueJTAPIServerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPIServerIndex.setDescription("An arbitrary integer, a unique value for each JTAPI Server.")


class _CueJTAPIServerName_Type(SnmpAdminString):
    """Custom type cueJTAPIServerName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CueJTAPIServerName_Type.__name__ = "SnmpAdminString"
_CueJTAPIServerName_Object = MibTableColumn
cueJTAPIServerName = _CueJTAPIServerName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 1, 1, 2),
    _CueJTAPIServerName_Type()
)
cueJTAPIServerName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueJTAPIServerName.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPIServerName.setDescription("Java Telephony Application Programming Interface (JTAPI) session server hostname.")
_CueJTAPIServerIPType_Type = InetAddressType
_CueJTAPIServerIPType_Object = MibTableColumn
cueJTAPIServerIPType = _CueJTAPIServerIPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 1, 1, 3),
    _CueJTAPIServerIPType_Type()
)
cueJTAPIServerIPType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueJTAPIServerIPType.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPIServerIPType.setDescription("Java Telephony Application Programming Interface (JTAPI) session server IP address type.")
_CueJTAPIServerIP_Type = InetAddress
_CueJTAPIServerIP_Object = MibTableColumn
cueJTAPIServerIP = _CueJTAPIServerIP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 1, 1, 4),
    _CueJTAPIServerIP_Type()
)
cueJTAPIServerIP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueJTAPIServerIP.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPIServerIP.setDescription("Java Telephony Application Programming Interface (JTAPI) session server IP address. The type of internet address is indicated by the value of cueJTAPIServerIPType.")


class _CueJTAPISubsystemState_Type(Integer32):
    """Custom type cueJTAPISubsystemState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("initializing", 2),
          ("inService", 3),
          ("outOfService", 4),
          ("shuttingDown", 5),
          ("shutDown", 6),
          ("partialService", 7))
    )


_CueJTAPISubsystemState_Type.__name__ = "Integer32"
_CueJTAPISubsystemState_Object = MibScalar
cueJTAPISubsystemState = _CueJTAPISubsystemState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 2),
    _CueJTAPISubsystemState_Type()
)
cueJTAPISubsystemState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueJTAPISubsystemState.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPISubsystemState.setDescription("Java Telephony Application Programming Interface (JTAPI) subsystem functional state. 'unknown' - Unknown. 'initializing' - Initializing. 'inService' - In service. 'outOfService' - Out of service. 'shuttingDown' - Shutting down. 'shutDown' - Shut down. 'partialService' - Partial service.")


class _CueJTAPIUsername_Type(SnmpAdminString):
    """Custom type cueJTAPIUsername based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 63),
    )


_CueJTAPIUsername_Type.__name__ = "SnmpAdminString"
_CueJTAPIUsername_Object = MibScalar
cueJTAPIUsername = _CueJTAPIUsername_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 3),
    _CueJTAPIUsername_Type()
)
cueJTAPIUsername.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueJTAPIUsername.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPIUsername.setDescription("Java Telephony Application Programming Interface (JTAPI) session user name.")


class _CueJTAPISoftwareVersion_Type(SnmpAdminString):
    """Custom type cueJTAPISoftwareVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 63),
    )


_CueJTAPISoftwareVersion_Type.__name__ = "SnmpAdminString"
_CueJTAPISoftwareVersion_Object = MibScalar
cueJTAPISoftwareVersion = _CueJTAPISoftwareVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 4),
    _CueJTAPISoftwareVersion_Type()
)
cueJTAPISoftwareVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueJTAPISoftwareVersion.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPISoftwareVersion.setDescription("Java Telephony Application Programming Interface (JTAPI) software version string.")


class _CueJTAPIPortsRegistered_Type(Gauge32):
    """Custom type cueJTAPIPortsRegistered based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_CueJTAPIPortsRegistered_Type.__name__ = "Gauge32"
_CueJTAPIPortsRegistered_Object = MibScalar
cueJTAPIPortsRegistered = _CueJTAPIPortsRegistered_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 4, 5),
    _CueJTAPIPortsRegistered_Type()
)
cueJTAPIPortsRegistered.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueJTAPIPortsRegistered.setStatus("current")
if mibBuilder.loadTexts:
    cueJTAPIPortsRegistered.setDescription("Current number of Java Telephony Application Programming Interface (JTAPI) ports registered.")
_CueSystemDefaults_ObjectIdentity = ObjectIdentity
cueSystemDefaults = _CueSystemDefaults_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 5)
)


class _CueDefaultMailboxSize_Type(Unsigned32):
    """Custom type cueDefaultMailboxSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueDefaultMailboxSize_Type.__name__ = "Unsigned32"
_CueDefaultMailboxSize_Object = MibScalar
cueDefaultMailboxSize = _CueDefaultMailboxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 5, 1),
    _CueDefaultMailboxSize_Type()
)
cueDefaultMailboxSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueDefaultMailboxSize.setStatus("current")
if mibBuilder.loadTexts:
    cueDefaultMailboxSize.setUnits("seconds")
if mibBuilder.loadTexts:
    cueDefaultMailboxSize.setDescription("Default mailbox size in seconds. New mailboxes will have this default size.")


class _CueDefaultGreetingSize_Type(Unsigned32):
    """Custom type cueDefaultGreetingSize based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueDefaultGreetingSize_Type.__name__ = "Unsigned32"
_CueDefaultGreetingSize_Object = MibScalar
cueDefaultGreetingSize = _CueDefaultGreetingSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 5, 2),
    _CueDefaultGreetingSize_Type()
)
cueDefaultGreetingSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueDefaultGreetingSize.setStatus("current")
if mibBuilder.loadTexts:
    cueDefaultGreetingSize.setUnits("seconds")
if mibBuilder.loadTexts:
    cueDefaultGreetingSize.setDescription("Default greeting length in seconds. New mailboxes will have this default maximum greeting length.")


class _CueDefaultMessageSizeMax_Type(Unsigned32):
    """Custom type cueDefaultMessageSizeMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueDefaultMessageSizeMax_Type.__name__ = "Unsigned32"
_CueDefaultMessageSizeMax_Object = MibScalar
cueDefaultMessageSizeMax = _CueDefaultMessageSizeMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 5, 3),
    _CueDefaultMessageSizeMax_Type()
)
cueDefaultMessageSizeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueDefaultMessageSizeMax.setStatus("current")
if mibBuilder.loadTexts:
    cueDefaultMessageSizeMax.setUnits("seconds")
if mibBuilder.loadTexts:
    cueDefaultMessageSizeMax.setDescription("Default maximum message length in seconds. New mailboxes will have this default maximum single message length.")


class _CueDefaultMessageExpiryTime_Type(Unsigned32):
    """Custom type cueDefaultMessageExpiryTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueDefaultMessageExpiryTime_Type.__name__ = "Unsigned32"
_CueDefaultMessageExpiryTime_Object = MibScalar
cueDefaultMessageExpiryTime = _CueDefaultMessageExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 1, 5, 4),
    _CueDefaultMessageExpiryTime_Type()
)
cueDefaultMessageExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueDefaultMessageExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cueDefaultMessageExpiryTime.setUnits("days")
if mibBuilder.loadTexts:
    cueDefaultMessageExpiryTime.setDescription("Default message age before deletion in days. New mailboxes will have this default age limit.")
_CueUsage_ObjectIdentity = ObjectIdentity
cueUsage = _CueUsage_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2)
)
_CueUsageScalars_ObjectIdentity = ObjectIdentity
cueUsageScalars = _CueUsageScalars_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1)
)


class _CueLicensedPortsMax_Type(Unsigned32):
    """Custom type cueLicensedPortsMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_CueLicensedPortsMax_Type.__name__ = "Unsigned32"
_CueLicensedPortsMax_Object = MibScalar
cueLicensedPortsMax = _CueLicensedPortsMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 1),
    _CueLicensedPortsMax_Type()
)
cueLicensedPortsMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueLicensedPortsMax.setStatus("current")
if mibBuilder.loadTexts:
    cueLicensedPortsMax.setDescription("Maximum number of call processing ports. This is limited by the type of license purchased.")


class _CueActiveCalls_Type(Gauge32):
    """Custom type cueActiveCalls based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1023),
    )


_CueActiveCalls_Type.__name__ = "Gauge32"
_CueActiveCalls_Object = MibScalar
cueActiveCalls = _CueActiveCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 2),
    _CueActiveCalls_Type()
)
cueActiveCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueActiveCalls.setStatus("current")
if mibBuilder.loadTexts:
    cueActiveCalls.setDescription("Number of calls in progress. The number of active calls is limited by cueLicensedPortsMax.")


class _CuePersonalMailboxes_Type(Gauge32):
    """Custom type cuePersonalMailboxes based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CuePersonalMailboxes_Type.__name__ = "Gauge32"
_CuePersonalMailboxes_Object = MibScalar
cuePersonalMailboxes = _CuePersonalMailboxes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 3),
    _CuePersonalMailboxes_Type()
)
cuePersonalMailboxes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePersonalMailboxes.setStatus("current")
if mibBuilder.loadTexts:
    cuePersonalMailboxes.setDescription("Current number of personal mailboxes. A personal mailbox holds a user's voicemail messages.")


class _CueGeneralDeliveryMailboxes_Type(Gauge32):
    """Custom type cueGeneralDeliveryMailboxes based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueGeneralDeliveryMailboxes_Type.__name__ = "Gauge32"
_CueGeneralDeliveryMailboxes_Object = MibScalar
cueGeneralDeliveryMailboxes = _CueGeneralDeliveryMailboxes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 4),
    _CueGeneralDeliveryMailboxes_Type()
)
cueGeneralDeliveryMailboxes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueGeneralDeliveryMailboxes.setStatus("current")
if mibBuilder.loadTexts:
    cueGeneralDeliveryMailboxes.setDescription("Current number of general delivery mailboxes. A general delivery mailbox is used to distribute a message to a list of users. Examples would be department or company wide messages via voicemail.")


class _CueOrphanedMailboxes_Type(Gauge32):
    """Custom type cueOrphanedMailboxes based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueOrphanedMailboxes_Type.__name__ = "Gauge32"
_CueOrphanedMailboxes_Object = MibScalar
cueOrphanedMailboxes = _CueOrphanedMailboxes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 5),
    _CueOrphanedMailboxes_Type()
)
cueOrphanedMailboxes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueOrphanedMailboxes.setStatus("current")
if mibBuilder.loadTexts:
    cueOrphanedMailboxes.setDescription("Current number of mailboxes not associated with an owner. This may occur if the user is deleted, but the mailbox is not. The mailbox will continue to take up its defined cueAllocatedCapacity on the storage media.")


class _CueCapacityOfVoicemail_Type(Unsigned32):
    """Custom type cueCapacityOfVoicemail based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CueCapacityOfVoicemail_Type.__name__ = "Unsigned32"
_CueCapacityOfVoicemail_Object = MibScalar
cueCapacityOfVoicemail = _CueCapacityOfVoicemail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 6),
    _CueCapacityOfVoicemail_Type()
)
cueCapacityOfVoicemail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueCapacityOfVoicemail.setStatus("current")
if mibBuilder.loadTexts:
    cueCapacityOfVoicemail.setUnits("minutes")
if mibBuilder.loadTexts:
    cueCapacityOfVoicemail.setDescription("Licensed maximum capacity of voicemail in minutes. It is the ceiling for the sum of all user's mailboxes.")


class _CueAllocatedCapacity_Type(Unsigned32):
    """Custom type cueAllocatedCapacity based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CueAllocatedCapacity_Type.__name__ = "Unsigned32"
_CueAllocatedCapacity_Object = MibScalar
cueAllocatedCapacity = _CueAllocatedCapacity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 7),
    _CueAllocatedCapacity_Type()
)
cueAllocatedCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueAllocatedCapacity.setStatus("current")
if mibBuilder.loadTexts:
    cueAllocatedCapacity.setUnits("minutes")
if mibBuilder.loadTexts:
    cueAllocatedCapacity.setDescription("Allocated capacity of voicemail in minutes. This is the sum of each user's defined mailbox size, regardless of whether they are full or empty. The cueAllocatedCapacity cannot exceed the licensed cueCapacityOfVoicemail.")


class _CueTotalTimeUsed_Type(Gauge32):
    """Custom type cueTotalTimeUsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CueTotalTimeUsed_Type.__name__ = "Gauge32"
_CueTotalTimeUsed_Object = MibScalar
cueTotalTimeUsed = _CueTotalTimeUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 8),
    _CueTotalTimeUsed_Type()
)
cueTotalTimeUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueTotalTimeUsed.setStatus("current")
if mibBuilder.loadTexts:
    cueTotalTimeUsed.setUnits("minutes")
if mibBuilder.loadTexts:
    cueTotalTimeUsed.setDescription("Total time used in minutes for greetings and messages in all mailboxes. This cannot exceed the cueAllocatedCapacity. If all mailboxes are full, cueTotalTimeUsed will equal cueAllocatedCapacity.")


class _CuePercentTimeUsed_Type(Gauge32):
    """Custom type cuePercentTimeUsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CuePercentTimeUsed_Type.__name__ = "Gauge32"
_CuePercentTimeUsed_Object = MibScalar
cuePercentTimeUsed = _CuePercentTimeUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 9),
    _CuePercentTimeUsed_Type()
)
cuePercentTimeUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePercentTimeUsed.setStatus("current")
if mibBuilder.loadTexts:
    cuePercentTimeUsed.setUnits("percent")
if mibBuilder.loadTexts:
    cuePercentTimeUsed.setDescription("Percentage of total time used for greetings and messages in all mailboxes relative to the licensed cueCapacityOfVoicemail.")


class _CueMessageTimeUsed_Type(Gauge32):
    """Custom type cueMessageTimeUsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CueMessageTimeUsed_Type.__name__ = "Gauge32"
_CueMessageTimeUsed_Object = MibScalar
cueMessageTimeUsed = _CueMessageTimeUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 10),
    _CueMessageTimeUsed_Type()
)
cueMessageTimeUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMessageTimeUsed.setStatus("current")
if mibBuilder.loadTexts:
    cueMessageTimeUsed.setUnits("seconds")
if mibBuilder.loadTexts:
    cueMessageTimeUsed.setDescription("Message time used in seconds. This is the total of all messages stored in all mailboxes.")


class _CueMessageCount_Type(Gauge32):
    """Custom type cueMessageCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueMessageCount_Type.__name__ = "Gauge32"
_CueMessageCount_Object = MibScalar
cueMessageCount = _CueMessageCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 11),
    _CueMessageCount_Type()
)
cueMessageCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMessageCount.setStatus("current")
if mibBuilder.loadTexts:
    cueMessageCount.setDescription("Total number of messages stored in all mailboxes.")


class _CueAverageMessageLength_Type(Gauge32):
    """Custom type cueAverageMessageLength based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueAverageMessageLength_Type.__name__ = "Gauge32"
_CueAverageMessageLength_Object = MibScalar
cueAverageMessageLength = _CueAverageMessageLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 12),
    _CueAverageMessageLength_Type()
)
cueAverageMessageLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueAverageMessageLength.setStatus("current")
if mibBuilder.loadTexts:
    cueAverageMessageLength.setUnits("seconds")
if mibBuilder.loadTexts:
    cueAverageMessageLength.setDescription("Average message length in seconds of all messages stored in all mailboxes.")


class _CueGreetingTimeUsed_Type(Gauge32):
    """Custom type cueGreetingTimeUsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CueGreetingTimeUsed_Type.__name__ = "Gauge32"
_CueGreetingTimeUsed_Object = MibScalar
cueGreetingTimeUsed = _CueGreetingTimeUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 13),
    _CueGreetingTimeUsed_Type()
)
cueGreetingTimeUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueGreetingTimeUsed.setStatus("current")
if mibBuilder.loadTexts:
    cueGreetingTimeUsed.setUnits("seconds")
if mibBuilder.loadTexts:
    cueGreetingTimeUsed.setDescription("Greeting time used in seconds for all greetings in all mailboxes.")


class _CueGreetingCount_Type(Gauge32):
    """Custom type cueGreetingCount based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueGreetingCount_Type.__name__ = "Gauge32"
_CueGreetingCount_Object = MibScalar
cueGreetingCount = _CueGreetingCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 14),
    _CueGreetingCount_Type()
)
cueGreetingCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueGreetingCount.setStatus("current")
if mibBuilder.loadTexts:
    cueGreetingCount.setDescription("The number of greetings in all mailboxes.")


class _CueAverageGreetingLength_Type(Gauge32):
    """Custom type cueAverageGreetingLength based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueAverageGreetingLength_Type.__name__ = "Gauge32"
_CueAverageGreetingLength_Object = MibScalar
cueAverageGreetingLength = _CueAverageGreetingLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 15),
    _CueAverageGreetingLength_Type()
)
cueAverageGreetingLength.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueAverageGreetingLength.setStatus("current")
if mibBuilder.loadTexts:
    cueAverageGreetingLength.setUnits("seconds")
if mibBuilder.loadTexts:
    cueAverageGreetingLength.setDescription("Average greeting length in seconds.")
_CueMessagesLeft_Type = Counter32
_CueMessagesLeft_Object = MibScalar
cueMessagesLeft = _CueMessagesLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 16),
    _CueMessagesLeft_Type()
)
cueMessagesLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMessagesLeft.setStatus("current")
if mibBuilder.loadTexts:
    cueMessagesLeft.setDescription("Number of messages left in all mailboxes since the last boot.")
_CueMessagesRetrieved_Type = Counter32
_CueMessagesRetrieved_Object = MibScalar
cueMessagesRetrieved = _CueMessagesRetrieved_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 17),
    _CueMessagesRetrieved_Type()
)
cueMessagesRetrieved.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMessagesRetrieved.setStatus("current")
if mibBuilder.loadTexts:
    cueMessagesRetrieved.setDescription("Number of messages retrieved from all mailboxes since the last boot.")
_CueMessagesDeleted_Type = Counter32
_CueMessagesDeleted_Object = MibScalar
cueMessagesDeleted = _CueMessagesDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 18),
    _CueMessagesDeleted_Type()
)
cueMessagesDeleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMessagesDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cueMessagesDeleted.setDescription("Number of messages deleted from all mailboxes since the last boot.")


class _CueLicensedMailboxesMax_Type(Unsigned32):
    """Custom type cueLicensedMailboxesMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CueLicensedMailboxesMax_Type.__name__ = "Unsigned32"
_CueLicensedMailboxesMax_Object = MibScalar
cueLicensedMailboxesMax = _CueLicensedMailboxesMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 19),
    _CueLicensedMailboxesMax_Type()
)
cueLicensedMailboxesMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueLicensedMailboxesMax.setStatus("current")
if mibBuilder.loadTexts:
    cueLicensedMailboxesMax.setDescription("Licensed maximum number of mailboxes. Enhanced licenses may be purchased to increase this limit.")


class _CueMailboxesAbove90PercentFull_Type(Unsigned32):
    """Custom type cueMailboxesAbove90PercentFull based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CueMailboxesAbove90PercentFull_Type.__name__ = "Unsigned32"
_CueMailboxesAbove90PercentFull_Object = MibScalar
cueMailboxesAbove90PercentFull = _CueMailboxesAbove90PercentFull_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 1, 20),
    _CueMailboxesAbove90PercentFull_Type()
)
cueMailboxesAbove90PercentFull.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMailboxesAbove90PercentFull.setStatus("current")
if mibBuilder.loadTexts:
    cueMailboxesAbove90PercentFull.setDescription("Number of mailboxes that are at least 90 percent full. This is an indication of general use.")
_CueMboxTable_Object = MibTable
cueMboxTable = _CueMboxTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cueMboxTable.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxTable.setDescription("A list of mailbox entries.")
_CueMboxEntry_Object = MibTableRow
cueMboxEntry = _CueMboxEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1)
)
cueMboxEntry.setIndexNames(
    (0, "CISCO-UNITY-EXPRESS-MIB", "cueMboxIndex"),
)
if mibBuilder.loadTexts:
    cueMboxEntry.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxEntry.setDescription("An entry containing information about a particular mailbox.")


class _CueMboxIndex_Type(Unsigned32):
    """Custom type cueMboxIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CueMboxIndex_Type.__name__ = "Unsigned32"
_CueMboxIndex_Object = MibTableColumn
cueMboxIndex = _CueMboxIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 1),
    _CueMboxIndex_Type()
)
cueMboxIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cueMboxIndex.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxIndex.setDescription("A unique value, greater than zero, for each mailbox.")


class _CueMboxOwner_Type(SnmpAdminString):
    """Custom type cueMboxOwner based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 63),
    )


_CueMboxOwner_Type.__name__ = "SnmpAdminString"
_CueMboxOwner_Object = MibTableColumn
cueMboxOwner = _CueMboxOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 2),
    _CueMboxOwner_Type()
)
cueMboxOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxOwner.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxOwner.setDescription("The user name of the mailbox owner.")


class _CueMboxPrimaryExtension_Type(SnmpAdminString):
    """Custom type cueMboxPrimaryExtension based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 15),
    )


_CueMboxPrimaryExtension_Type.__name__ = "SnmpAdminString"
_CueMboxPrimaryExtension_Object = MibTableColumn
cueMboxPrimaryExtension = _CueMboxPrimaryExtension_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 3),
    _CueMboxPrimaryExtension_Type()
)
cueMboxPrimaryExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxPrimaryExtension.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxPrimaryExtension.setDescription("The phone extension number of the mailbox owner.")


class _CueMboxType_Type(Integer32):
    """Custom type cueMboxType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("personal", 1),
          ("generalDelivery", 2))
    )


_CueMboxType_Type.__name__ = "Integer32"
_CueMboxType_Object = MibTableColumn
cueMboxType = _CueMboxType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 4),
    _CueMboxType_Type()
)
cueMboxType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxType.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxType.setDescription("The type of mailbox. A personal mailbox stores messages for a user. A general delivery mailbox distributes broadcast messages to a list of users. 'personal' - Personal mailbox of the owner. 'generalDelivery' - Assigned to a group for delivery.")
_CueMboxDescription_Type = SnmpAdminString
_CueMboxDescription_Object = MibTableColumn
cueMboxDescription = _CueMboxDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 5),
    _CueMboxDescription_Type()
)
cueMboxDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxDescription.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxDescription.setDescription("A textual string containing information about the mailbox.")


class _CueMboxSize_Type(Gauge32):
    """Custom type cueMboxSize based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueMboxSize_Type.__name__ = "Gauge32"
_CueMboxSize_Object = MibTableColumn
cueMboxSize = _CueMboxSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 6),
    _CueMboxSize_Type()
)
cueMboxSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxSize.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxSize.setUnits("seconds")
if mibBuilder.loadTexts:
    cueMboxSize.setDescription("Total number of seconds allocated for greetings and messages.")


class _CueMboxTimeUsed_Type(Gauge32):
    """Custom type cueMboxTimeUsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueMboxTimeUsed_Type.__name__ = "Gauge32"
_CueMboxTimeUsed_Object = MibTableColumn
cueMboxTimeUsed = _CueMboxTimeUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 7),
    _CueMboxTimeUsed_Type()
)
cueMboxTimeUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxTimeUsed.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxTimeUsed.setUnits("seconds")
if mibBuilder.loadTexts:
    cueMboxTimeUsed.setDescription("Time used for greetings and messages in seconds for this mailbox. cueMboxTimeUsed cannot exceed cueMboxSize.")


class _CueMboxPercentTimeUsed_Type(Gauge32):
    """Custom type cueMboxPercentTimeUsed based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 100),
    )


_CueMboxPercentTimeUsed_Type.__name__ = "Gauge32"
_CueMboxPercentTimeUsed_Object = MibTableColumn
cueMboxPercentTimeUsed = _CueMboxPercentTimeUsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 8),
    _CueMboxPercentTimeUsed_Type()
)
cueMboxPercentTimeUsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxPercentTimeUsed.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxPercentTimeUsed.setUnits("percent")
if mibBuilder.loadTexts:
    cueMboxPercentTimeUsed.setDescription("Percentage of cueMboxSize taken by greetings and messages in this mailbox.")


class _CueMboxNumberOfMessages_Type(Gauge32):
    """Custom type cueMboxNumberOfMessages based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueMboxNumberOfMessages_Type.__name__ = "Gauge32"
_CueMboxNumberOfMessages_Object = MibTableColumn
cueMboxNumberOfMessages = _CueMboxNumberOfMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 9),
    _CueMboxNumberOfMessages_Type()
)
cueMboxNumberOfMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxNumberOfMessages.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxNumberOfMessages.setDescription("Number of messages in the mailbox.")


class _CueMboxNumberOfNewMessages_Type(Gauge32):
    """Custom type cueMboxNumberOfNewMessages based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueMboxNumberOfNewMessages_Type.__name__ = "Gauge32"
_CueMboxNumberOfNewMessages_Object = MibTableColumn
cueMboxNumberOfNewMessages = _CueMboxNumberOfNewMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 10),
    _CueMboxNumberOfNewMessages_Type()
)
cueMboxNumberOfNewMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxNumberOfNewMessages.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxNumberOfNewMessages.setDescription("Number of new messages in the mailbox.")


class _CueMboxNumberOfSavedMessages_Type(Gauge32):
    """Custom type cueMboxNumberOfSavedMessages based on Gauge32"""
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueMboxNumberOfSavedMessages_Type.__name__ = "Gauge32"
_CueMboxNumberOfSavedMessages_Object = MibTableColumn
cueMboxNumberOfSavedMessages = _CueMboxNumberOfSavedMessages_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 11),
    _CueMboxNumberOfSavedMessages_Type()
)
cueMboxNumberOfSavedMessages.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxNumberOfSavedMessages.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxNumberOfSavedMessages.setDescription("Number of saved messages in the mailbox.")


class _CueMboxMessageSizeMax_Type(Unsigned32):
    """Custom type cueMboxMessageSizeMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueMboxMessageSizeMax_Type.__name__ = "Unsigned32"
_CueMboxMessageSizeMax_Object = MibTableColumn
cueMboxMessageSizeMax = _CueMboxMessageSizeMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 12),
    _CueMboxMessageSizeMax_Type()
)
cueMboxMessageSizeMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxMessageSizeMax.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxMessageSizeMax.setUnits("seconds")
if mibBuilder.loadTexts:
    cueMboxMessageSizeMax.setDescription("Maximum number of seconds for a single message.")


class _CueMboxMessageExpiryTime_Type(Unsigned32):
    """Custom type cueMboxMessageExpiryTime based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueMboxMessageExpiryTime_Type.__name__ = "Unsigned32"
_CueMboxMessageExpiryTime_Object = MibTableColumn
cueMboxMessageExpiryTime = _CueMboxMessageExpiryTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 13),
    _CueMboxMessageExpiryTime_Type()
)
cueMboxMessageExpiryTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxMessageExpiryTime.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxMessageExpiryTime.setUnits("days")
if mibBuilder.loadTexts:
    cueMboxMessageExpiryTime.setDescription("Message expiration time in days before a message is deleted from the mailbox.")
_CueMboxPlayTutorial_Type = TruthValue
_CueMboxPlayTutorial_Object = MibTableColumn
cueMboxPlayTutorial = _CueMboxPlayTutorial_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 14),
    _CueMboxPlayTutorial_Type()
)
cueMboxPlayTutorial.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxPlayTutorial.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxPlayTutorial.setDescription("Indicates if the tutorial will be played at the next message retrieval. 'true' - The tutorial will be played at the next message retrieval. 'false' - The tutorial will not be played at the next message retrieval.")


class _CueMboxGreetingType_Type(Integer32):
    """Custom type cueMboxGreetingType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("standard", 1),
          ("alternate", 2))
    )


_CueMboxGreetingType_Type.__name__ = "Integer32"
_CueMboxGreetingType_Object = MibTableColumn
cueMboxGreetingType = _CueMboxGreetingType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 15),
    _CueMboxGreetingType_Type()
)
cueMboxGreetingType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxGreetingType.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxGreetingType.setDescription("The type of greeting played to the caller. A standard greeting uses only the owner's recorded name. A custom greeting allows the user to record the full message played to callers. 'standard' - System greeting with owner's recorded name. 'alternate' - Owner custom greeting.")
_CueMboxEnabled_Type = TruthValue
_CueMboxEnabled_Object = MibTableColumn
cueMboxEnabled = _CueMboxEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 16),
    _CueMboxEnabled_Type()
)
cueMboxEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxEnabled.setDescription("Indicates if the mailbox is enabled for use.")
_CueMboxBusy_Type = TruthValue
_CueMboxBusy_Object = MibTableColumn
cueMboxBusy = _CueMboxBusy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 17),
    _CueMboxBusy_Type()
)
cueMboxBusy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxBusy.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxBusy.setDescription("Indicates if the mailbox currently in use.")
_CueMboxMWIState_Type = TruthValue
_CueMboxMWIState_Object = MibTableColumn
cueMboxMWIState = _CueMboxMWIState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 2, 2, 1, 18),
    _CueMboxMWIState_Type()
)
cueMboxMWIState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueMboxMWIState.setStatus("current")
if mibBuilder.loadTexts:
    cueMboxMWIState.setDescription("Indicates if the message waiting indicator (MWI) light on the user's phone is activated.")
_CueSecurity_ObjectIdentity = ObjectIdentity
cueSecurity = _CueSecurity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3)
)
_CueLoginInfo_ObjectIdentity = ObjectIdentity
cueLoginInfo = _CueLoginInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 1)
)
_CueLoginAttempts_Type = Counter32
_CueLoginAttempts_Object = MibScalar
cueLoginAttempts = _CueLoginAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 1, 1),
    _CueLoginAttempts_Type()
)
cueLoginAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueLoginAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cueLoginAttempts.setDescription("Total number of login attempts from the GUI. This includes both success and failure.")
_CueLoginUsernameFailures_Type = Counter32
_CueLoginUsernameFailures_Object = MibScalar
cueLoginUsernameFailures = _CueLoginUsernameFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 1, 2),
    _CueLoginUsernameFailures_Type()
)
cueLoginUsernameFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueLoginUsernameFailures.setStatus("current")
if mibBuilder.loadTexts:
    cueLoginUsernameFailures.setDescription("Number of GUI logins rejected for unknown username.")
_CueLoginPasswordFailures_Type = Counter32
_CueLoginPasswordFailures_Object = MibScalar
cueLoginPasswordFailures = _CueLoginPasswordFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 1, 3),
    _CueLoginPasswordFailures_Type()
)
cueLoginPasswordFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueLoginPasswordFailures.setStatus("current")
if mibBuilder.loadTexts:
    cueLoginPasswordFailures.setDescription("Number of GUI logins rejected for incorrect password.")
_CuePINInfo_ObjectIdentity = ObjectIdentity
cuePINInfo = _CuePINInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 2)
)
_CuePINAttempts_Type = Counter32
_CuePINAttempts_Object = MibScalar
cuePINAttempts = _CuePINAttempts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 2, 1),
    _CuePINAttempts_Type()
)
cuePINAttempts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePINAttempts.setStatus("current")
if mibBuilder.loadTexts:
    cuePINAttempts.setDescription("Total number of voicemail PIN password attempts while trying to access a mailbox. This includes successes and failures.")
_CuePINResets_Type = Counter32
_CuePINResets_Object = MibScalar
cuePINResets = _CuePINResets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 2, 2),
    _CuePINResets_Type()
)
cuePINResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePINResets.setStatus("current")
if mibBuilder.loadTexts:
    cuePINResets.setDescription("Number of PIN resets, overriding a current voicemail PIN password.")
_CuePINUidFailures_Type = Counter32
_CuePINUidFailures_Object = MibScalar
cuePINUidFailures = _CuePINUidFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 2, 3),
    _CuePINUidFailures_Type()
)
cuePINUidFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePINUidFailures.setStatus("current")
if mibBuilder.loadTexts:
    cuePINUidFailures.setDescription("Number of failed voicemail PIN attempts due to a bad User ID (uid) while trying to access a mailbox.")
_CuePINPasswordFailures_Type = Counter32
_CuePINPasswordFailures_Object = MibScalar
cuePINPasswordFailures = _CuePINPasswordFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 3, 2, 4),
    _CuePINPasswordFailures_Type()
)
cuePINPasswordFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePINPasswordFailures.setStatus("current")
if mibBuilder.loadTexts:
    cuePINPasswordFailures.setDescription("Number of failed voicemail PIN attempts due to a bad password while trying to access a mailbox.")
_CueNotif_ObjectIdentity = ObjectIdentity
cueNotif = _CueNotif_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4)
)
_CueNotifConfig_ObjectIdentity = ObjectIdentity
cueNotifConfig = _CueNotifConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 1)
)


class _CueNotifEnable_Type(TruthValue):
    """Custom type cueNotifEnable based on TruthValue"""
    defaultValue = 1


_CueNotifEnable_Type.__name__ = "TruthValue"
_CueNotifEnable_Object = MibScalar
cueNotifEnable = _CueNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 1, 1),
    _CueNotifEnable_Type()
)
cueNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cueNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    cueNotifEnable.setDescription("Indicates if notifications should be generated. 'true' - Notifications will be sent to targets registered via the CUE CLI. 'false' - Notifications will not be sent. Default value for this object is true because frequency of the notification generation is not very high. The following notifications are controlled by this object. - ciscoUnityExpressApplAlert - ciscoUnityExpressStorageAlert - ciscoUnityExpressSecurityAlert - ciscoUnityExpressCallMgrAlert - ciscoUnityExpressRescExhausted - ciscoUnityExpressBackupAlert - ciscoUnityExpressNTPAlert")
_CueNotifInfo_ObjectIdentity = ObjectIdentity
cueNotifInfo = _CueNotifInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 2)
)


class _CueNotifSeverity_Type(Integer32):
    """Custom type cueNotifSeverity based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("error", 1),
          ("warning", 2),
          ("informational", 3))
    )


_CueNotifSeverity_Type.__name__ = "Integer32"
_CueNotifSeverity_Object = MibScalar
cueNotifSeverity = _CueNotifSeverity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 2, 1),
    _CueNotifSeverity_Type()
)
cueNotifSeverity.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cueNotifSeverity.setStatus("current")
if mibBuilder.loadTexts:
    cueNotifSeverity.setDescription("The classification on the event severity. 'error' - Significant problem. 'warning' - Not immediately significant. 'informational' - Information only.")
_CueNotifDate_Type = DateAndTime
_CueNotifDate_Object = MibScalar
cueNotifDate = _CueNotifDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 2, 2),
    _CueNotifDate_Type()
)
cueNotifDate.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cueNotifDate.setStatus("current")
if mibBuilder.loadTexts:
    cueNotifDate.setDescription("The date and time the notification occurred at the source.")
_CueNotifDescription_Type = SnmpAdminString
_CueNotifDescription_Object = MibScalar
cueNotifDescription = _CueNotifDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 2, 3),
    _CueNotifDescription_Type()
)
cueNotifDescription.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cueNotifDescription.setStatus("current")
if mibBuilder.loadTexts:
    cueNotifDescription.setDescription("Description of the notification.")
_CueNotifDetail_Type = SnmpAdminString
_CueNotifDetail_Object = MibScalar
cueNotifDetail = _CueNotifDetail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 2, 4),
    _CueNotifDetail_Type()
)
cueNotifDetail.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    cueNotifDetail.setStatus("current")
if mibBuilder.loadTexts:
    cueNotifDetail.setDescription("Detail information on error encountered.")
_CueNotifSecurity_ObjectIdentity = ObjectIdentity
cueNotifSecurity = _CueNotifSecurity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 3)
)


class _CueLoginUsernameThresh_Type(Unsigned32):
    """Custom type cueLoginUsernameThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueLoginUsernameThresh_Type.__name__ = "Unsigned32"
_CueLoginUsernameThresh_Object = MibScalar
cueLoginUsernameThresh = _CueLoginUsernameThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 3, 1),
    _CueLoginUsernameThresh_Type()
)
cueLoginUsernameThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueLoginUsernameThresh.setStatus("current")
if mibBuilder.loadTexts:
    cueLoginUsernameThresh.setDescription("Notification threshold for failed login attempts due to bad user name. A notification is sent if this threshold is exceeded within a 5 minute period.")


class _CueLoginPasswordThresh_Type(Unsigned32):
    """Custom type cueLoginPasswordThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CueLoginPasswordThresh_Type.__name__ = "Unsigned32"
_CueLoginPasswordThresh_Object = MibScalar
cueLoginPasswordThresh = _CueLoginPasswordThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 3, 2),
    _CueLoginPasswordThresh_Type()
)
cueLoginPasswordThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueLoginPasswordThresh.setStatus("current")
if mibBuilder.loadTexts:
    cueLoginPasswordThresh.setDescription("Notification threshold for failed login attempts due to bad password. A notification is sent if this threshold is exceeded within a 5 minute period.")


class _CuePINUidThresh_Type(Unsigned32):
    """Custom type cuePINUidThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CuePINUidThresh_Type.__name__ = "Unsigned32"
_CuePINUidThresh_Object = MibScalar
cuePINUidThresh = _CuePINUidThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 3, 3),
    _CuePINUidThresh_Type()
)
cuePINUidThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePINUidThresh.setStatus("current")
if mibBuilder.loadTexts:
    cuePINUidThresh.setDescription("Notification threshold for failed PIN authentication attempts due to bad user id number. A notification is sent if this threshold is exceeded within a 5 minute period.")


class _CuePINPasswordThresh_Type(Unsigned32):
    """Custom type cuePINPasswordThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CuePINPasswordThresh_Type.__name__ = "Unsigned32"
_CuePINPasswordThresh_Object = MibScalar
cuePINPasswordThresh = _CuePINPasswordThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 3, 4),
    _CuePINPasswordThresh_Type()
)
cuePINPasswordThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePINPasswordThresh.setStatus("current")
if mibBuilder.loadTexts:
    cuePINPasswordThresh.setDescription("Notification threshold for failed PIN authentication attempts due to bad password. A notification is sent if this threshold is exceeded within a 5 minute period.")


class _CuePINResetThresh_Type(Unsigned32):
    """Custom type cuePINResetThresh based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CuePINResetThresh_Type.__name__ = "Unsigned32"
_CuePINResetThresh_Object = MibScalar
cuePINResetThresh = _CuePINResetThresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 4, 3, 5),
    _CuePINResetThresh_Type()
)
cuePINResetThresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cuePINResetThresh.setStatus("current")
if mibBuilder.loadTexts:
    cuePINResetThresh.setDescription("Notification threshold for PIN password resets. A notification is sent if this threshold is exceeded within a 5 minute period.")
_CueBackupRestore_ObjectIdentity = ObjectIdentity
cueBackupRestore = _CueBackupRestore_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 5)
)
_CueBRHistoryTable_Object = MibTable
cueBRHistoryTable = _CueBRHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cueBRHistoryTable.setStatus("current")
if mibBuilder.loadTexts:
    cueBRHistoryTable.setDescription("A list of voicemail backup restore entries.")
_CueBRHistoryEntry_Object = MibTableRow
cueBRHistoryEntry = _CueBRHistoryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 5, 1, 1)
)
cueBRHistoryEntry.setIndexNames(
    (0, "CISCO-UNITY-EXPRESS-MIB", "cueBRHistoryIndex"),
)
if mibBuilder.loadTexts:
    cueBRHistoryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cueBRHistoryEntry.setDescription("An entry containing information about a past voicemail backup or restore operation.")


class _CueBRHistoryIndex_Type(Unsigned32):
    """Custom type cueBRHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )


_CueBRHistoryIndex_Type.__name__ = "Unsigned32"
_CueBRHistoryIndex_Object = MibTableColumn
cueBRHistoryIndex = _CueBRHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 5, 1, 1, 1),
    _CueBRHistoryIndex_Type()
)
cueBRHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cueBRHistoryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cueBRHistoryIndex.setDescription("A unique value, greater than zero, for each entry.")


class _CueBRHistoryOperation_Type(Integer32):
    """Custom type cueBRHistoryOperation based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("backup", 1),
          ("restore", 2))
    )


_CueBRHistoryOperation_Type.__name__ = "Integer32"
_CueBRHistoryOperation_Object = MibTableColumn
cueBRHistoryOperation = _CueBRHistoryOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 5, 1, 1, 2),
    _CueBRHistoryOperation_Type()
)
cueBRHistoryOperation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueBRHistoryOperation.setStatus("current")
if mibBuilder.loadTexts:
    cueBRHistoryOperation.setDescription("The type of operation. 'backup' - Backup of voicemail information. 'restore' - Restore of voicemail information.")
_CueBRHistoryDate_Type = DateAndTime
_CueBRHistoryDate_Object = MibTableColumn
cueBRHistoryDate = _CueBRHistoryDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 5, 1, 1, 3),
    _CueBRHistoryDate_Type()
)
cueBRHistoryDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueBRHistoryDate.setStatus("current")
if mibBuilder.loadTexts:
    cueBRHistoryDate.setDescription("Date and time of the operation.")


class _CueBRHistoryResult_Type(Integer32):
    """Custom type cueBRHistoryResult based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("success", 1),
          ("failure", 2))
    )


_CueBRHistoryResult_Type.__name__ = "Integer32"
_CueBRHistoryResult_Object = MibTableColumn
cueBRHistoryResult = _CueBRHistoryResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 1, 5, 1, 1, 4),
    _CueBRHistoryResult_Type()
)
cueBRHistoryResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cueBRHistoryResult.setStatus("current")
if mibBuilder.loadTexts:
    cueBRHistoryResult.setDescription("Backup or Restore operation result. 'success' - The operation was a success. 'failure' - The operation was a failure.")
_CiscoUnityExpressMIBConform_ObjectIdentity = ObjectIdentity
ciscoUnityExpressMIBConform = _CiscoUnityExpressMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2)
)
_CiscoUnityExpressMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoUnityExpressMIBCompliances = _CiscoUnityExpressMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 1)
)
_CiscoUnityExpressMIBGroups_ObjectIdentity = ObjectIdentity
ciscoUnityExpressMIBGroups = _CiscoUnityExpressMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 2)
)

# Managed Objects groups

cueSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 2, 1)
)
cueSystemGroup.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueShutdownRequest"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueAVTNumber"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueVoicemailNumber"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueAANumber"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueHardwareModuleType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueCallControlAgentType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSIPGatewayName"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSIPGatewayIPType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSIPGatewayIP"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSIPPort"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIServerName"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIServerIPType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIServerIP"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPISubsystemState"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIUsername"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPISoftwareVersion"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIPortsRegistered"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueDefaultMailboxSize"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueDefaultGreetingSize"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueDefaultMessageSizeMax"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueDefaultMessageExpiryTime"))
)
if mibBuilder.loadTexts:
    cueSystemGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cueSystemGroup.setDescription("General system parameters. It comprises of everything under cueSystem object.")

cueUsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 2, 2)
)
cueUsageGroup.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueLicensedPortsMax"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueActiveCalls"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePersonalMailboxes"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueGeneralDeliveryMailboxes"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueOrphanedMailboxes"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueCapacityOfVoicemail"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueAllocatedCapacity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueTotalTimeUsed"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePercentTimeUsed"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMessageTimeUsed"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMessageCount"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueAverageMessageLength"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueGreetingTimeUsed"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueGreetingCount"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueAverageGreetingLength"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxOwner"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxPrimaryExtension"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxSize"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxTimeUsed"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxPercentTimeUsed"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxNumberOfMessages"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxNumberOfNewMessages"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxNumberOfSavedMessages"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxMessageSizeMax"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxMessageExpiryTime"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxPlayTutorial"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxGreetingType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxEnabled"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxBusy"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMboxMWIState"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMessagesLeft"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMessagesRetrieved"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMessagesDeleted"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueLicensedMailboxesMax"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueMailboxesAbove90PercentFull"))
)
if mibBuilder.loadTexts:
    cueUsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cueUsageGroup.setDescription("Voicemail usage parameters. It comprises of everything under cueUsage object.")

cueSecurityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 2, 3)
)
cueSecurityGroup.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueLoginAttempts"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueLoginUsernameFailures"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueLoginPasswordFailures"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePINAttempts"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePINResets"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePINUidFailures"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePINPasswordFailures"))
)
if mibBuilder.loadTexts:
    cueSecurityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cueSecurityGroup.setDescription("Security information. It comprises of everything under cueSecurity object.")

cueNotifGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 2, 4)
)
cueNotifGroup.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueNotifEnable"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifSeverity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDetail"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueLoginUsernameThresh"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueLoginPasswordThresh"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePINUidThresh"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePINPasswordThresh"),
        ("CISCO-UNITY-EXPRESS-MIB", "cuePINResetThresh"))
)
if mibBuilder.loadTexts:
    cueNotifGroup.setStatus("current")
if mibBuilder.loadTexts:
    cueNotifGroup.setDescription("Notification parameters. It comprises of everything under cueNotif object.")

cueBackupRestoreGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 2, 6)
)
cueBackupRestoreGroup.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueBRHistoryOperation"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueBRHistoryDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueBRHistoryResult"))
)
if mibBuilder.loadTexts:
    cueBackupRestoreGroup.setStatus("current")
if mibBuilder.loadTexts:
    cueBackupRestoreGroup.setDescription("Voicemail backup and restore parameters.")

cueSystemGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 2, 7)
)
cueSystemGroupRev1.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueShutdownRequest"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueAVTNumber"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueVoicemailNumber"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueAANumber"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueCallControlAgentType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSIPGatewayName"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSIPGatewayIPType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSIPGatewayIP"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSIPPort"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIServerName"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIServerIPType"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIServerIP"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPISubsystemState"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIUsername"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPISoftwareVersion"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueJTAPIPortsRegistered"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueDefaultMailboxSize"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueDefaultGreetingSize"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueDefaultMessageSizeMax"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueDefaultMessageExpiryTime"))
)
if mibBuilder.loadTexts:
    cueSystemGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cueSystemGroupRev1.setDescription("General system parameters. It comprises of everything under cueSystem object.")


# Notification objects

ciscoUnityExpressApplAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 0, 1)
)
ciscoUnityExpressApplAlert.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueNotifSeverity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDetail"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressApplAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressApplAlert.setDescription("Notification related to applications running on Cisco Unity Express. This notification is sent when application state is changed for example changed from running to down or vice versa.")

ciscoUnityExpressStorageAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 0, 2)
)
ciscoUnityExpressStorageAlert.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueNotifSeverity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDetail"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressStorageAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressStorageAlert.setDescription("Notification when storage device degradation is excessive.")

ciscoUnityExpressSecurityAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 0, 3)
)
ciscoUnityExpressSecurityAlert.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueNotifSeverity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDetail"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressSecurityAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressSecurityAlert.setDescription("Notification when a possible security issue is detected.")

ciscoUnityExpressCallMgrAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 0, 4)
)
ciscoUnityExpressCallMgrAlert.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueNotifSeverity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDetail"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressCallMgrAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressCallMgrAlert.setDescription("Notification when the connection to the call manager is lost.")

ciscoUnityExpressRescExhausted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 0, 5)
)
ciscoUnityExpressRescExhausted.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueNotifSeverity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDetail"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressRescExhausted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressRescExhausted.setDescription("Notification indicates that the CUE has run out of a certain specified type of resource. For example, when all JTAPI or SIP ports are in used, new incoming call can not be made, at that time this notification will be generated.")

ciscoUnityExpressBackupAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 0, 6)
)
ciscoUnityExpressBackupAlert.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueNotifSeverity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDetail"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressBackupAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressBackupAlert.setDescription("Notification of a voicemail backup failure.")

ciscoUnityExpressNTPAlert = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 0, 7)
)
ciscoUnityExpressNTPAlert.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueNotifSeverity"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDate"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDescription"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifDetail"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressNTPAlert.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressNTPAlert.setDescription("Notification of a Network Time Protocol (NTP) error.")


# Notifications groups

ciscoUnityExpressMIBNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 2, 5)
)
ciscoUnityExpressMIBNotificationsGroup.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressApplAlert"),
        ("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressStorageAlert"),
        ("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressSecurityAlert"),
        ("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressCallMgrAlert"),
        ("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressRescExhausted"),
        ("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressBackupAlert"),
        ("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressNTPAlert"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressMIBNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressMIBNotificationsGroup.setDescription("A collection of traps.")


# Agent capabilities


# Module compliance

ciscoUnityExpressMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 1, 1)
)
ciscoUnityExpressMIBCompliance.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueSystemGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueUsageGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSecurityGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressMIBNotificationsGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueBackupRestoreGroup"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Unity Express MIB.")

ciscoUnityExpressMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 420, 2, 1, 2)
)
ciscoUnityExpressMIBComplianceRev1.setObjects(
      *(("CISCO-UNITY-EXPRESS-MIB", "cueSystemGroupRev1"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueUsageGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueSecurityGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueNotifGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "ciscoUnityExpressMIBNotificationsGroup"),
        ("CISCO-UNITY-EXPRESS-MIB", "cueBackupRestoreGroup"))
)
if mibBuilder.loadTexts:
    ciscoUnityExpressMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityExpressMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Unity Express MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-UNITY-EXPRESS-MIB",
    **{"ciscoUnityExpressMIB": ciscoUnityExpressMIB,
       "ciscoUnityExpressMIBNotifs": ciscoUnityExpressMIBNotifs,
       "ciscoUnityExpressApplAlert": ciscoUnityExpressApplAlert,
       "ciscoUnityExpressStorageAlert": ciscoUnityExpressStorageAlert,
       "ciscoUnityExpressSecurityAlert": ciscoUnityExpressSecurityAlert,
       "ciscoUnityExpressCallMgrAlert": ciscoUnityExpressCallMgrAlert,
       "ciscoUnityExpressRescExhausted": ciscoUnityExpressRescExhausted,
       "ciscoUnityExpressBackupAlert": ciscoUnityExpressBackupAlert,
       "ciscoUnityExpressNTPAlert": ciscoUnityExpressNTPAlert,
       "ciscoUnityExpressMIBObjects": ciscoUnityExpressMIBObjects,
       "cueSystem": cueSystem,
       "cueSystemControl": cueSystemControl,
       "cueShutdownRequest": cueShutdownRequest,
       "cueSystemScalars": cueSystemScalars,
       "cueAVTNumber": cueAVTNumber,
       "cueVoicemailNumber": cueVoicemailNumber,
       "cueAANumber": cueAANumber,
       "cueHardwareModuleType": cueHardwareModuleType,
       "cueCallControlAgentType": cueCallControlAgentType,
       "cueSIPInfo": cueSIPInfo,
       "cueSIPGatewayName": cueSIPGatewayName,
       "cueSIPGatewayIPType": cueSIPGatewayIPType,
       "cueSIPGatewayIP": cueSIPGatewayIP,
       "cueSIPPort": cueSIPPort,
       "cueJTAPIInfo": cueJTAPIInfo,
       "cueJTAPIServerTable": cueJTAPIServerTable,
       "cueJTAPIServerEntry": cueJTAPIServerEntry,
       "cueJTAPIServerIndex": cueJTAPIServerIndex,
       "cueJTAPIServerName": cueJTAPIServerName,
       "cueJTAPIServerIPType": cueJTAPIServerIPType,
       "cueJTAPIServerIP": cueJTAPIServerIP,
       "cueJTAPISubsystemState": cueJTAPISubsystemState,
       "cueJTAPIUsername": cueJTAPIUsername,
       "cueJTAPISoftwareVersion": cueJTAPISoftwareVersion,
       "cueJTAPIPortsRegistered": cueJTAPIPortsRegistered,
       "cueSystemDefaults": cueSystemDefaults,
       "cueDefaultMailboxSize": cueDefaultMailboxSize,
       "cueDefaultGreetingSize": cueDefaultGreetingSize,
       "cueDefaultMessageSizeMax": cueDefaultMessageSizeMax,
       "cueDefaultMessageExpiryTime": cueDefaultMessageExpiryTime,
       "cueUsage": cueUsage,
       "cueUsageScalars": cueUsageScalars,
       "cueLicensedPortsMax": cueLicensedPortsMax,
       "cueActiveCalls": cueActiveCalls,
       "cuePersonalMailboxes": cuePersonalMailboxes,
       "cueGeneralDeliveryMailboxes": cueGeneralDeliveryMailboxes,
       "cueOrphanedMailboxes": cueOrphanedMailboxes,
       "cueCapacityOfVoicemail": cueCapacityOfVoicemail,
       "cueAllocatedCapacity": cueAllocatedCapacity,
       "cueTotalTimeUsed": cueTotalTimeUsed,
       "cuePercentTimeUsed": cuePercentTimeUsed,
       "cueMessageTimeUsed": cueMessageTimeUsed,
       "cueMessageCount": cueMessageCount,
       "cueAverageMessageLength": cueAverageMessageLength,
       "cueGreetingTimeUsed": cueGreetingTimeUsed,
       "cueGreetingCount": cueGreetingCount,
       "cueAverageGreetingLength": cueAverageGreetingLength,
       "cueMessagesLeft": cueMessagesLeft,
       "cueMessagesRetrieved": cueMessagesRetrieved,
       "cueMessagesDeleted": cueMessagesDeleted,
       "cueLicensedMailboxesMax": cueLicensedMailboxesMax,
       "cueMailboxesAbove90PercentFull": cueMailboxesAbove90PercentFull,
       "cueMboxTable": cueMboxTable,
       "cueMboxEntry": cueMboxEntry,
       "cueMboxIndex": cueMboxIndex,
       "cueMboxOwner": cueMboxOwner,
       "cueMboxPrimaryExtension": cueMboxPrimaryExtension,
       "cueMboxType": cueMboxType,
       "cueMboxDescription": cueMboxDescription,
       "cueMboxSize": cueMboxSize,
       "cueMboxTimeUsed": cueMboxTimeUsed,
       "cueMboxPercentTimeUsed": cueMboxPercentTimeUsed,
       "cueMboxNumberOfMessages": cueMboxNumberOfMessages,
       "cueMboxNumberOfNewMessages": cueMboxNumberOfNewMessages,
       "cueMboxNumberOfSavedMessages": cueMboxNumberOfSavedMessages,
       "cueMboxMessageSizeMax": cueMboxMessageSizeMax,
       "cueMboxMessageExpiryTime": cueMboxMessageExpiryTime,
       "cueMboxPlayTutorial": cueMboxPlayTutorial,
       "cueMboxGreetingType": cueMboxGreetingType,
       "cueMboxEnabled": cueMboxEnabled,
       "cueMboxBusy": cueMboxBusy,
       "cueMboxMWIState": cueMboxMWIState,
       "cueSecurity": cueSecurity,
       "cueLoginInfo": cueLoginInfo,
       "cueLoginAttempts": cueLoginAttempts,
       "cueLoginUsernameFailures": cueLoginUsernameFailures,
       "cueLoginPasswordFailures": cueLoginPasswordFailures,
       "cuePINInfo": cuePINInfo,
       "cuePINAttempts": cuePINAttempts,
       "cuePINResets": cuePINResets,
       "cuePINUidFailures": cuePINUidFailures,
       "cuePINPasswordFailures": cuePINPasswordFailures,
       "cueNotif": cueNotif,
       "cueNotifConfig": cueNotifConfig,
       "cueNotifEnable": cueNotifEnable,
       "cueNotifInfo": cueNotifInfo,
       "cueNotifSeverity": cueNotifSeverity,
       "cueNotifDate": cueNotifDate,
       "cueNotifDescription": cueNotifDescription,
       "cueNotifDetail": cueNotifDetail,
       "cueNotifSecurity": cueNotifSecurity,
       "cueLoginUsernameThresh": cueLoginUsernameThresh,
       "cueLoginPasswordThresh": cueLoginPasswordThresh,
       "cuePINUidThresh": cuePINUidThresh,
       "cuePINPasswordThresh": cuePINPasswordThresh,
       "cuePINResetThresh": cuePINResetThresh,
       "cueBackupRestore": cueBackupRestore,
       "cueBRHistoryTable": cueBRHistoryTable,
       "cueBRHistoryEntry": cueBRHistoryEntry,
       "cueBRHistoryIndex": cueBRHistoryIndex,
       "cueBRHistoryOperation": cueBRHistoryOperation,
       "cueBRHistoryDate": cueBRHistoryDate,
       "cueBRHistoryResult": cueBRHistoryResult,
       "ciscoUnityExpressMIBConform": ciscoUnityExpressMIBConform,
       "ciscoUnityExpressMIBCompliances": ciscoUnityExpressMIBCompliances,
       "ciscoUnityExpressMIBCompliance": ciscoUnityExpressMIBCompliance,
       "ciscoUnityExpressMIBComplianceRev1": ciscoUnityExpressMIBComplianceRev1,
       "ciscoUnityExpressMIBGroups": ciscoUnityExpressMIBGroups,
       "cueSystemGroup": cueSystemGroup,
       "cueUsageGroup": cueUsageGroup,
       "cueSecurityGroup": cueSecurityGroup,
       "cueNotifGroup": cueNotifGroup,
       "ciscoUnityExpressMIBNotificationsGroup": ciscoUnityExpressMIBNotificationsGroup,
       "cueBackupRestoreGroup": cueBackupRestoreGroup,
       "cueSystemGroupRev1": cueSystemGroupRev1}
)
