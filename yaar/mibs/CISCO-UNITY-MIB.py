# SNMP MIB module (CISCO-UNITY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-UNITY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:11:00 2026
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

ciscoUnityMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385)
)
if mibBuilder.loadTexts:
    ciscoUnityMIB.setRevisions(
        ("2005-12-12 00:00",
         "2004-01-06 00:00")
    )
if mibBuilder.loadTexts:
    ciscoUnityMIB.setLastUpdated("200512120000Z")
if mibBuilder.loadTexts:
    ciscoUnityMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoUnityMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-unity@cisco.com")
if mibBuilder.loadTexts:
    ciscoUnityMIB.setDescription("The MIB Module for the management of Cisco Unity server. Cisco Unity is a Unified Communications solution that provides advanced, convergence-based communication services. The MIB presents provision and statistics information. ACRONYMS AMIS Analog Messaging Interface Standard MWI Message Waiting Indicator TRAP Telephone Record and Playback TTS Text-To-Speech UM Unified Messaging VMI Visual Messaging Interface VPIM Voice Profile for Internet Mail")


# Types definitions


# TEXTUAL-CONVENTIONS



class CiscoUnityIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used as the Index into a table. A positive value is used to identify a unique entry in the table."


class CiscoUnityServerStatus(TextualConvention, Integer32):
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
        *(("stopped", 1),
          ("starting", 2),
          ("running", 3),
          ("stopping", 4))
    )

    if mibBuilder.loadTexts:
        description = "This textual convention is used to indicate the current status of the local Unity server. stopped(1) The main Cisco Unity process is stopped starting(2) The main Cisco Unity process is starting running(3) The main Cisco Unity process is in normal operational mode stopping(4) The main Cisco Unity process is shutting down"


# MIB Managed Objects in the order of their OIDs

_CiscoUnityMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoUnityMIBNotifs = _CiscoUnityMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 0)
)
_CiscoUnityMIBObjects_ObjectIdentity = ObjectIdentity
ciscoUnityMIBObjects = _CiscoUnityMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1)
)
_CiscoUnityGeneralInfo_ObjectIdentity = ObjectIdentity
ciscoUnityGeneralInfo = _CiscoUnityGeneralInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1)
)
_CiscoUnityTable_Object = MibTable
ciscoUnityTable = _CiscoUnityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoUnityTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityTable.setDescription("The table containing information about all the Unity servers on the network visible to the local Unity server.")
_CiscoUnityEntry_Object = MibTableRow
ciscoUnityEntry = _CiscoUnityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 1, 1)
)
ciscoUnityEntry.setIndexNames(
    (0, "CISCO-UNITY-MIB", "ciscoUnityIndex"),
)
if mibBuilder.loadTexts:
    ciscoUnityEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEntry.setDescription("An entry (conceptual row) in the Unity table, containing the information about a Unity server.")
_CiscoUnityIndex_Type = CiscoUnityIndex
_CiscoUnityIndex_Object = MibTableColumn
ciscoUnityIndex = _CiscoUnityIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 1, 1, 1),
    _CiscoUnityIndex_Type()
)
ciscoUnityIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoUnityIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityIndex.setDescription("An arbitrary integer, selected by the local Unity, which uniquely identifies a Unity server on the network.")
_CiscoUnityName_Type = SnmpAdminString
_CiscoUnityName_Object = MibTableColumn
ciscoUnityName = _CiscoUnityName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 1, 1, 2),
    _CiscoUnityName_Type()
)
ciscoUnityName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityName.setDescription("The host name of the Unity server.")


class _CiscoUnityVersion_Type(SnmpAdminString):
    """Custom type ciscoUnityVersion based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CiscoUnityVersion_Type.__name__ = "SnmpAdminString"
_CiscoUnityVersion_Object = MibTableColumn
ciscoUnityVersion = _CiscoUnityVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 1, 1, 3),
    _CiscoUnityVersion_Type()
)
ciscoUnityVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityVersion.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityVersion.setDescription("The version number of the Unity server software.")
_CiscoUnityPortTable_Object = MibTable
ciscoUnityPortTable = _CiscoUnityPortTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2)
)
if mibBuilder.loadTexts:
    ciscoUnityPortTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortTable.setDescription("The table containing information about the configuration of ports on the local Unity server.")
_CiscoUnityPortEntry_Object = MibTableRow
ciscoUnityPortEntry = _CiscoUnityPortEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1)
)
ciscoUnityPortEntry.setIndexNames(
    (0, "CISCO-UNITY-MIB", "ciscoUnityPortIndex"),
)
if mibBuilder.loadTexts:
    ciscoUnityPortEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortEntry.setDescription("An entry (conceptual row) in the Port table, containing the information about the port configuration on the local Unity server.")
_CiscoUnityPortIndex_Type = CiscoUnityIndex
_CiscoUnityPortIndex_Object = MibTableColumn
ciscoUnityPortIndex = _CiscoUnityPortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 1),
    _CiscoUnityPortIndex_Type()
)
ciscoUnityPortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoUnityPortIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortIndex.setDescription("An arbitrary integer, selected by the local Unity, which uniquely identifies a port on the local Unity server.")


class _CiscoUnityPortNumber_Type(Unsigned32):
    """Custom type ciscoUnityPortNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityPortNumber_Type.__name__ = "Unsigned32"
_CiscoUnityPortNumber_Object = MibTableColumn
ciscoUnityPortNumber = _CiscoUnityPortNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 2),
    _CiscoUnityPortNumber_Type()
)
ciscoUnityPortNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortNumber.setDescription("The Unity voice messaging port number.")


class _CiscoUnityPortIntegration_Type(SnmpAdminString):
    """Custom type ciscoUnityPortIntegration based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CiscoUnityPortIntegration_Type.__name__ = "SnmpAdminString"
_CiscoUnityPortIntegration_Object = MibTableColumn
ciscoUnityPortIntegration = _CiscoUnityPortIntegration_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 3),
    _CiscoUnityPortIntegration_Type()
)
ciscoUnityPortIntegration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortIntegration.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortIntegration.setDescription("The phone system integration to which this port belongs. This could be Cisco CallManager or a traditional PBX.")


class _CiscoUnityPortExtension_Type(SnmpAdminString):
    """Custom type ciscoUnityPortExtension based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_CiscoUnityPortExtension_Type.__name__ = "SnmpAdminString"
_CiscoUnityPortExtension_Object = MibTableColumn
ciscoUnityPortExtension = _CiscoUnityPortExtension_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 4),
    _CiscoUnityPortExtension_Type()
)
ciscoUnityPortExtension.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortExtension.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortExtension.setDescription("The extension for the port as assigned on the phone system.")
_CiscoUnityPortEnabled_Type = TruthValue
_CiscoUnityPortEnabled_Object = MibTableColumn
ciscoUnityPortEnabled = _CiscoUnityPortEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 5),
    _CiscoUnityPortEnabled_Type()
)
ciscoUnityPortEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortEnabled.setDescription("This indicates whether this port is enabled on the local Unity server.")
_CiscoUnityPortAnswerCalls_Type = TruthValue
_CiscoUnityPortAnswerCalls_Object = MibTableColumn
ciscoUnityPortAnswerCalls = _CiscoUnityPortAnswerCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 6),
    _CiscoUnityPortAnswerCalls_Type()
)
ciscoUnityPortAnswerCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortAnswerCalls.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortAnswerCalls.setDescription("This indicates whether this port is designated to answer incoming calls.")
_CiscoUnityPortMessageNotif_Type = TruthValue
_CiscoUnityPortMessageNotif_Object = MibTableColumn
ciscoUnityPortMessageNotif = _CiscoUnityPortMessageNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 7),
    _CiscoUnityPortMessageNotif_Type()
)
ciscoUnityPortMessageNotif.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortMessageNotif.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortMessageNotif.setDescription("This indicates whether this port is designated for notifying subscribers of messages.")
_CiscoUnityPortDialoutMWI_Type = TruthValue
_CiscoUnityPortDialoutMWI_Object = MibTableColumn
ciscoUnityPortDialoutMWI = _CiscoUnityPortDialoutMWI_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 8),
    _CiscoUnityPortDialoutMWI_Type()
)
ciscoUnityPortDialoutMWI.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortDialoutMWI.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortDialoutMWI.setDescription("This indicates whether this port is designated for turning MWIs on and off.")
_CiscoUnityPortAMISDelivery_Type = TruthValue
_CiscoUnityPortAMISDelivery_Object = MibTableColumn
ciscoUnityPortAMISDelivery = _CiscoUnityPortAMISDelivery_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 9),
    _CiscoUnityPortAMISDelivery_Type()
)
ciscoUnityPortAMISDelivery.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortAMISDelivery.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortAMISDelivery.setDescription("This indicates whether this port is designated for making outbound AMIS calls to deliver voice messages from Unity subscribers to users on another voice messaging system.")
_CiscoUnityPortTRAPConnection_Type = TruthValue
_CiscoUnityPortTRAPConnection_Object = MibTableColumn
ciscoUnityPortTRAPConnection = _CiscoUnityPortTRAPConnection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 10),
    _CiscoUnityPortTRAPConnection_Type()
)
ciscoUnityPortTRAPConnection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortTRAPConnection.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortTRAPConnection.setDescription("This indicates whether this port is designated for use by subscribers as a Telephone Recording And Playback (TRAP) device in Unity web applications and e-mail clients.")
_CiscoUnityPortActivity_Type = SnmpAdminString
_CiscoUnityPortActivity_Object = MibTableColumn
ciscoUnityPortActivity = _CiscoUnityPortActivity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 11),
    _CiscoUnityPortActivity_Type()
)
ciscoUnityPortActivity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortActivity.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortActivity.setDescription("The port activity of the voice mail port. This value is available to monitor port activity over time. The specific value of this object is not as useful as monitoring for the changing of this value. During normal operation this value should change several times during a call. You can use this value to watch for abnormal operation that might indicate a problem with this voice mail port. For example, if you monitor this value and do not detect a change in value for a long time (like 60 minutes) it could be an indication of a problem with that voice mail port. There are other explanations as well so more investigation on the server should be conducted before taking any action with the voice mail port.")


class _CiscoUnityPortObjectId_Type(SnmpAdminString):
    """Custom type ciscoUnityPortObjectId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 38),
    )


_CiscoUnityPortObjectId_Type.__name__ = "SnmpAdminString"
_CiscoUnityPortObjectId_Object = MibTableColumn
ciscoUnityPortObjectId = _CiscoUnityPortObjectId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 1, 2, 1, 12),
    _CiscoUnityPortObjectId_Type()
)
ciscoUnityPortObjectId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortObjectId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortObjectId.setReference("RFC-4122 A Universally Unique IDentifier (UUID) URN Namespace.")
if mibBuilder.loadTexts:
    ciscoUnityPortObjectId.setDescription("A globally unique, system-generated identifier for a port object. The ObjectId (UUID or GUID) uniquely identifies the port for the lifetime of this port. A UUID is 128 bits long, and can guarantee uniqueness across space and time.")
_CiscoUnityGlobalInfo_ObjectIdentity = ObjectIdentity
ciscoUnityGlobalInfo = _CiscoUnityGlobalInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2)
)
_CiscoUnityServerState_Type = CiscoUnityServerStatus
_CiscoUnityServerState_Object = MibScalar
ciscoUnityServerState = _CiscoUnityServerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 1),
    _CiscoUnityServerState_Type()
)
ciscoUnityServerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityServerState.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityServerState.setDescription("The current state of the local Unity server.")


class _CiscoUnityPorts_Type(Unsigned32):
    """Custom type ciscoUnityPorts based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityPorts_Type.__name__ = "Unsigned32"
_CiscoUnityPorts_Object = MibScalar
ciscoUnityPorts = _CiscoUnityPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 2),
    _CiscoUnityPorts_Type()
)
ciscoUnityPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPorts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPorts.setDescription("The total number of ports on the local Unity server.")


class _CiscoUnityPortsActive_Type(Unsigned32):
    """Custom type ciscoUnityPortsActive based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityPortsActive_Type.__name__ = "Unsigned32"
_CiscoUnityPortsActive_Object = MibScalar
ciscoUnityPortsActive = _CiscoUnityPortsActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 3),
    _CiscoUnityPortsActive_Type()
)
ciscoUnityPortsActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortsActive.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortsActive.setDescription("The total number of ports that are currently active with calls.")


class _CiscoUnityPortsInbound_Type(Unsigned32):
    """Custom type ciscoUnityPortsInbound based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityPortsInbound_Type.__name__ = "Unsigned32"
_CiscoUnityPortsInbound_Object = MibScalar
ciscoUnityPortsInbound = _CiscoUnityPortsInbound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 4),
    _CiscoUnityPortsInbound_Type()
)
ciscoUnityPortsInbound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortsInbound.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortsInbound.setDescription("The total number of ports that are designated to answer incoming calls.")


class _CiscoUnityPortsInboundActive_Type(Unsigned32):
    """Custom type ciscoUnityPortsInboundActive based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityPortsInboundActive_Type.__name__ = "Unsigned32"
_CiscoUnityPortsInboundActive_Object = MibScalar
ciscoUnityPortsInboundActive = _CiscoUnityPortsInboundActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 5),
    _CiscoUnityPortsInboundActive_Type()
)
ciscoUnityPortsInboundActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortsInboundActive.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortsInboundActive.setDescription("The number of inbound ports that are currently active with calls.")


class _CiscoUnityPortsOutbound_Type(Unsigned32):
    """Custom type ciscoUnityPortsOutbound based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityPortsOutbound_Type.__name__ = "Unsigned32"
_CiscoUnityPortsOutbound_Object = MibScalar
ciscoUnityPortsOutbound = _CiscoUnityPortsOutbound_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 6),
    _CiscoUnityPortsOutbound_Type()
)
ciscoUnityPortsOutbound.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortsOutbound.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortsOutbound.setDescription("The total number of ports that are designated for outbound calls (includes message notification, MWI dialout and AMIS delivery).")


class _CiscoUnityPortsOutboundActive_Type(Unsigned32):
    """Custom type ciscoUnityPortsOutboundActive based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityPortsOutboundActive_Type.__name__ = "Unsigned32"
_CiscoUnityPortsOutboundActive_Object = MibScalar
ciscoUnityPortsOutboundActive = _CiscoUnityPortsOutboundActive_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 7),
    _CiscoUnityPortsOutboundActive_Type()
)
ciscoUnityPortsOutboundActive.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityPortsOutboundActive.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortsOutboundActive.setDescription("The number of outbound ports that are currently active with calls.")


class _CiscoUnityLicLanguagesMax_Type(Unsigned32):
    """Custom type ciscoUnityLicLanguagesMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityLicLanguagesMax_Type.__name__ = "Unsigned32"
_CiscoUnityLicLanguagesMax_Object = MibScalar
ciscoUnityLicLanguagesMax = _CiscoUnityLicLanguagesMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 8),
    _CiscoUnityLicLanguagesMax_Type()
)
ciscoUnityLicLanguagesMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicLanguagesMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicLanguagesMax.setDescription("The number of languages that Unity may use concurrently.")


class _CiscoUnityLicTTSSessionsMax_Type(Unsigned32):
    """Custom type ciscoUnityLicTTSSessionsMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityLicTTSSessionsMax_Type.__name__ = "Unsigned32"
_CiscoUnityLicTTSSessionsMax_Object = MibScalar
ciscoUnityLicTTSSessionsMax = _CiscoUnityLicTTSSessionsMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 9),
    _CiscoUnityLicTTSSessionsMax_Type()
)
ciscoUnityLicTTSSessionsMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicTTSSessionsMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicTTSSessionsMax.setDescription("The maximum number of ports licensed for Text-to-Speech operations.")


class _CiscoUnityLicSubscribersMax_Type(Unsigned32):
    """Custom type ciscoUnityLicSubscribersMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoUnityLicSubscribersMax_Type.__name__ = "Unsigned32"
_CiscoUnityLicSubscribersMax_Object = MibScalar
ciscoUnityLicSubscribersMax = _CiscoUnityLicSubscribersMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 10),
    _CiscoUnityLicSubscribersMax_Type()
)
ciscoUnityLicSubscribersMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicSubscribersMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicSubscribersMax.setDescription("The maximum number of subscribers licensed.")


class _CiscoUnityLicUMSubscribersMax_Type(Unsigned32):
    """Custom type ciscoUnityLicUMSubscribersMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoUnityLicUMSubscribersMax_Type.__name__ = "Unsigned32"
_CiscoUnityLicUMSubscribersMax_Object = MibScalar
ciscoUnityLicUMSubscribersMax = _CiscoUnityLicUMSubscribersMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 11),
    _CiscoUnityLicUMSubscribersMax_Type()
)
ciscoUnityLicUMSubscribersMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicUMSubscribersMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicUMSubscribersMax.setDescription("The maximum number of subscribers licensed for unified messaging.")


class _CiscoUnityLicVMISubscribersMax_Type(Unsigned32):
    """Custom type ciscoUnityLicVMISubscribersMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoUnityLicVMISubscribersMax_Type.__name__ = "Unsigned32"
_CiscoUnityLicVMISubscribersMax_Object = MibScalar
ciscoUnityLicVMISubscribersMax = _CiscoUnityLicVMISubscribersMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 12),
    _CiscoUnityLicVMISubscribersMax_Type()
)
ciscoUnityLicVMISubscribersMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicVMISubscribersMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicVMISubscribersMax.setDescription("The maximum number of subscribers licensed for Visual Messaging Interface (VMI).")


class _CiscoUnityLicVoicePortsMax_Type(Unsigned32):
    """Custom type ciscoUnityLicVoicePortsMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityLicVoicePortsMax_Type.__name__ = "Unsigned32"
_CiscoUnityLicVoicePortsMax_Object = MibScalar
ciscoUnityLicVoicePortsMax = _CiscoUnityLicVoicePortsMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 13),
    _CiscoUnityLicVoicePortsMax_Type()
)
ciscoUnityLicVoicePortsMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicVoicePortsMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicVoicePortsMax.setDescription("The maximum number of voice ports licensed.")


class _CiscoUnityLicBridgeSessionsMax_Type(Unsigned32):
    """Custom type ciscoUnityLicBridgeSessionsMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_CiscoUnityLicBridgeSessionsMax_Type.__name__ = "Unsigned32"
_CiscoUnityLicBridgeSessionsMax_Object = MibScalar
ciscoUnityLicBridgeSessionsMax = _CiscoUnityLicBridgeSessionsMax_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 14),
    _CiscoUnityLicBridgeSessionsMax_Type()
)
ciscoUnityLicBridgeSessionsMax.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicBridgeSessionsMax.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicBridgeSessionsMax.setDescription("The maximum number of sessions licensed for Unity Bridge on the server.")
_CiscoUnityLicAMISIsLicensed_Type = TruthValue
_CiscoUnityLicAMISIsLicensed_Object = MibScalar
ciscoUnityLicAMISIsLicensed = _CiscoUnityLicAMISIsLicensed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 15),
    _CiscoUnityLicAMISIsLicensed_Type()
)
ciscoUnityLicAMISIsLicensed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicAMISIsLicensed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicAMISIsLicensed.setDescription("This indicates whether or not AMIS is licensed for this server.")
_CiscoUnityLicMaxMsgRecLenIsLic_Type = TruthValue
_CiscoUnityLicMaxMsgRecLenIsLic_Object = MibScalar
ciscoUnityLicMaxMsgRecLenIsLic = _CiscoUnityLicMaxMsgRecLenIsLic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 16),
    _CiscoUnityLicMaxMsgRecLenIsLic_Type()
)
ciscoUnityLicMaxMsgRecLenIsLic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicMaxMsgRecLenIsLic.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicMaxMsgRecLenIsLic.setDescription("This indicates whether or not this server is licensed to record voice mail messages of any length.")
_CiscoUnityLicPoolingIsEnabled_Type = TruthValue
_CiscoUnityLicPoolingIsEnabled_Object = MibScalar
ciscoUnityLicPoolingIsEnabled = _CiscoUnityLicPoolingIsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 17),
    _CiscoUnityLicPoolingIsEnabled_Type()
)
ciscoUnityLicPoolingIsEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicPoolingIsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicPoolingIsEnabled.setDescription("This indicates whether or not license pooling is enabled for this server.")
_CiscoUnityLicVPIMIsLicensed_Type = TruthValue
_CiscoUnityLicVPIMIsLicensed_Object = MibScalar
ciscoUnityLicVPIMIsLicensed = _CiscoUnityLicVPIMIsLicensed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 18),
    _CiscoUnityLicVPIMIsLicensed_Type()
)
ciscoUnityLicVPIMIsLicensed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicVPIMIsLicensed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicVPIMIsLicensed.setDescription("This indicates whether or not VPIM is licensed for this server.")
_CiscoUnityLicPrimaryServerIsLic_Type = TruthValue
_CiscoUnityLicPrimaryServerIsLic_Object = MibScalar
ciscoUnityLicPrimaryServerIsLic = _CiscoUnityLicPrimaryServerIsLic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 19),
    _CiscoUnityLicPrimaryServerIsLic_Type()
)
ciscoUnityLicPrimaryServerIsLic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicPrimaryServerIsLic.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicPrimaryServerIsLic.setDescription("This indicates whether or not this server is licensed to run as a primary/stand-alone Unity server.")
_CiscoUnityLicSecondServerIsLic_Type = TruthValue
_CiscoUnityLicSecondServerIsLic_Object = MibScalar
ciscoUnityLicSecondServerIsLic = _CiscoUnityLicSecondServerIsLic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 20),
    _CiscoUnityLicSecondServerIsLic_Type()
)
ciscoUnityLicSecondServerIsLic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicSecondServerIsLic.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicSecondServerIsLic.setDescription("This indicates whether or not a secondary (failover) server is licensed.")


class _CiscoUnityLicUtilSecondServer_Type(Unsigned32):
    """Custom type ciscoUnityLicUtilSecondServer based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1),
    )


_CiscoUnityLicUtilSecondServer_Type.__name__ = "Unsigned32"
_CiscoUnityLicUtilSecondServer_Object = MibScalar
ciscoUnityLicUtilSecondServer = _CiscoUnityLicUtilSecondServer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 21),
    _CiscoUnityLicUtilSecondServer_Type()
)
ciscoUnityLicUtilSecondServer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicUtilSecondServer.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicUtilSecondServer.setDescription("This indicates the current number of licensed secondary servers.")


class _CiscoUnityLicUtilSubs_Type(Unsigned32):
    """Custom type ciscoUnityLicUtilSubs based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoUnityLicUtilSubs_Type.__name__ = "Unsigned32"
_CiscoUnityLicUtilSubs_Object = MibScalar
ciscoUnityLicUtilSubs = _CiscoUnityLicUtilSubs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 22),
    _CiscoUnityLicUtilSubs_Type()
)
ciscoUnityLicUtilSubs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicUtilSubs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicUtilSubs.setDescription("This indicates the current number of licensed subscribers.")


class _CiscoUnityLicUtilVMISubs_Type(Unsigned32):
    """Custom type ciscoUnityLicUtilVMISubs based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoUnityLicUtilVMISubs_Type.__name__ = "Unsigned32"
_CiscoUnityLicUtilVMISubs_Object = MibScalar
ciscoUnityLicUtilVMISubs = _CiscoUnityLicUtilVMISubs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 2, 23),
    _CiscoUnityLicUtilVMISubs_Type()
)
ciscoUnityLicUtilVMISubs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoUnityLicUtilVMISubs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicUtilVMISubs.setDescription("This indicates the current number of subscribers that are licensed for VMI.")
_CiscoUnityNotificationsInfo_ObjectIdentity = ObjectIdentity
ciscoUnityNotificationsInfo = _CiscoUnityNotificationsInfo_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3)
)


class _CiscoUnityEventType_Type(Integer32):
    """Custom type ciscoUnityEventType based on Integer32"""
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


_CiscoUnityEventType_Type.__name__ = "Integer32"
_CiscoUnityEventType_Object = MibScalar
ciscoUnityEventType = _CiscoUnityEventType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 1),
    _CiscoUnityEventType_Type()
)
ciscoUnityEventType.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventType.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventType.setDescription("The classification on the event severity. error(1) Error events indicate significant problems that the user should know about warning(2) Warning events indicate problems that are not immediately significant, but that may indicate conditions that could cause future problems. informational(3) Information events indicate infrequent but significant successful operations.")
_CiscoUnityEventSource_Type = SnmpAdminString
_CiscoUnityEventSource_Object = MibScalar
ciscoUnityEventSource = _CiscoUnityEventSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 2),
    _CiscoUnityEventSource_Type()
)
ciscoUnityEventSource.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventSource.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventSource.setDescription("The software that logged the event, which can be either a program name, a component of the system, or a component of a large program.")
_CiscoUnityEventCategory_Type = SnmpAdminString
_CiscoUnityEventCategory_Object = MibScalar
ciscoUnityEventCategory = _CiscoUnityEventCategory_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 3),
    _CiscoUnityEventCategory_Type()
)
ciscoUnityEventCategory.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventCategory.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventCategory.setDescription("A classification of the event by the event source.")


class _CiscoUnityEventId_Type(Unsigned32):
    """Custom type ciscoUnityEventId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoUnityEventId_Type.__name__ = "Unsigned32"
_CiscoUnityEventId_Object = MibScalar
ciscoUnityEventId = _CiscoUnityEventId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 4),
    _CiscoUnityEventId_Type()
)
ciscoUnityEventId.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventId.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventId.setDescription("A number identifying the particular event type. The EventID and EventSource can be used to troubleshoot system problems.")
_CiscoUnityEventDate_Type = DateAndTime
_CiscoUnityEventDate_Object = MibScalar
ciscoUnityEventDate = _CiscoUnityEventDate_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 5),
    _CiscoUnityEventDate_Type()
)
ciscoUnityEventDate.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventDate.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventDate.setDescription("The date and time the event occurred.")
_CiscoUnityEventUser_Type = SnmpAdminString
_CiscoUnityEventUser_Object = MibScalar
ciscoUnityEventUser = _CiscoUnityEventUser_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 6),
    _CiscoUnityEventUser_Type()
)
ciscoUnityEventUser.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventUser.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventUser.setDescription("The user name of the user on whose behalf the event occurred. This name is the client ID if the event was actually caused by a server process, or the primary ID if impersonation is not taking place.")
_CiscoUnityEventComputer_Type = SnmpAdminString
_CiscoUnityEventComputer_Object = MibScalar
ciscoUnityEventComputer = _CiscoUnityEventComputer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 7),
    _CiscoUnityEventComputer_Type()
)
ciscoUnityEventComputer.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventComputer.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventComputer.setDescription("The name of the computer where the event occurred.")
_CiscoUnityEventDescription_Type = SnmpAdminString
_CiscoUnityEventDescription_Object = MibScalar
ciscoUnityEventDescription = _CiscoUnityEventDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 8),
    _CiscoUnityEventDescription_Type()
)
ciscoUnityEventDescription.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventDescription.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventDescription.setDescription("The event description indicates what happened or the significance of the event.")
_CiscoUnityEventEMSNotes_Type = SnmpAdminString
_CiscoUnityEventEMSNotes_Object = MibScalar
ciscoUnityEventEMSNotes = _CiscoUnityEventEMSNotes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 1, 3, 9),
    _CiscoUnityEventEMSNotes_Type()
)
ciscoUnityEventEMSNotes.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ciscoUnityEventEMSNotes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityEventEMSNotes.setDescription("The contents of the notes field as entered into the EMS for this monitored event.")
_CiscoUnityMIBConform_ObjectIdentity = ObjectIdentity
ciscoUnityMIBConform = _CiscoUnityMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2)
)
_CiscoUnityMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoUnityMIBCompliances = _CiscoUnityMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 1)
)
_CiscoUnityMIBGroups_ObjectIdentity = ObjectIdentity
ciscoUnityMIBGroups = _CiscoUnityMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 2)
)

# Managed Objects groups

ciscoUnityInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 2, 1)
)
ciscoUnityInfoGroup.setObjects(
      *(("CISCO-UNITY-MIB", "ciscoUnityName"),
        ("CISCO-UNITY-MIB", "ciscoUnityVersion"),
        ("CISCO-UNITY-MIB", "ciscoUnityServerState"),
        ("CISCO-UNITY-MIB", "ciscoUnityPorts"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortsActive"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortsInbound"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortsInboundActive"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortsOutbound"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortsOutboundActive"))
)
if mibBuilder.loadTexts:
    ciscoUnityInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityInfoGroup.setDescription("A collection of objects which provide info about the local Unity server.")

ciscoUnityPortInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 2, 2)
)
ciscoUnityPortInfoGroup.setObjects(
      *(("CISCO-UNITY-MIB", "ciscoUnityPortNumber"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortIntegration"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortExtension"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortEnabled"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortAnswerCalls"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortMessageNotif"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortDialoutMWI"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortAMISDelivery"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortTRAPConnection"))
)
if mibBuilder.loadTexts:
    ciscoUnityPortInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortInfoGroup.setDescription("A collection of objects which provide info about the port configuration of a Unity server.")

ciscoUnityNotificationsInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 2, 3)
)
ciscoUnityNotificationsInfoGroup.setObjects(
      *(("CISCO-UNITY-MIB", "ciscoUnityEventType"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventSource"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventCategory"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventId"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventDate"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventUser"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventComputer"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventDescription"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventEMSNotes"))
)
if mibBuilder.loadTexts:
    ciscoUnityNotificationsInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityNotificationsInfoGroup.setDescription("A collection of objects which provide info about all the Notifications generated by the Cisco Unity Agent.")

ciscoUnityLicInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 2, 5)
)
ciscoUnityLicInfoGroup.setObjects(
      *(("CISCO-UNITY-MIB", "ciscoUnityLicLanguagesMax"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicTTSSessionsMax"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicSubscribersMax"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicUMSubscribersMax"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicVMISubscribersMax"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicVoicePortsMax"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicBridgeSessionsMax"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicAMISIsLicensed"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicMaxMsgRecLenIsLic"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicPoolingIsEnabled"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicVPIMIsLicensed"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicPrimaryServerIsLic"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicSecondServerIsLic"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicUtilSecondServer"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicUtilSubs"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicUtilVMISubs"))
)
if mibBuilder.loadTexts:
    ciscoUnityLicInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityLicInfoGroup.setDescription("A collection of objects which provide info about the local Unity server.")

ciscoUnityPortInfoGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 2, 6)
)
ciscoUnityPortInfoGroup2.setObjects(
    ("CISCO-UNITY-MIB", "ciscoUnityPortActivity")
)
if mibBuilder.loadTexts:
    ciscoUnityPortInfoGroup2.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortInfoGroup2.setDescription("A collection of objects which provide info about the port configuration of a Unity Connection server.")

ciscoUnityPortInfoGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 2, 7)
)
ciscoUnityPortInfoGroup3.setObjects(
    ("CISCO-UNITY-MIB", "ciscoUnityPortObjectId")
)
if mibBuilder.loadTexts:
    ciscoUnityPortInfoGroup3.setStatus("current")
if mibBuilder.loadTexts:
    ciscoUnityPortInfoGroup3.setDescription("A collection of objects which provide info about the port configuration of a Unity Connection server. This object group is only implemented on Cisco Unity Connection.")


# Notification objects

ciscoUnityMonitoredEvent = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 0, 1)
)
ciscoUnityMonitoredEvent.setObjects(
      *(("CISCO-UNITY-MIB", "ciscoUnityEventType"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventSource"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventCategory"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventId"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventDate"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventUser"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventComputer"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventDescription"),
        ("CISCO-UNITY-MIB", "ciscoUnityEventEMSNotes"))
)
if mibBuilder.loadTexts:
    ciscoUnityMonitoredEvent.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityMonitoredEvent.setDescription("This Notification contains information from the Windows Event Log concerning an event that the Event Monitoring Service is configured to monitor.")


# Notifications groups

ciscoUnityNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 2, 4)
)
ciscoUnityNotificationsGroup.setObjects(
    ("CISCO-UNITY-MIB", "ciscoUnityMonitoredEvent")
)
if mibBuilder.loadTexts:
    ciscoUnityNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityNotificationsGroup.setDescription("A collection of notifications that are generated by the CISCO UNITY MIB Agent.")


# Agent capabilities


# Module compliance

ciscoUnityMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 1, 1)
)
ciscoUnityMIBCompliance.setObjects(
      *(("CISCO-UNITY-MIB", "ciscoUnityInfoGroup"),
        ("CISCO-UNITY-MIB", "ciscoUnityNotificationsInfoGroup"),
        ("CISCO-UNITY-MIB", "ciscoUnityNotificationsGroup"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortInfoGroup"))
)
if mibBuilder.loadTexts:
    ciscoUnityMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoUnityMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Unity MIB")

ciscoUnityMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 385, 2, 1, 2)
)
ciscoUnityMIBComplianceRev1.setObjects(
      *(("CISCO-UNITY-MIB", "ciscoUnityInfoGroup"),
        ("CISCO-UNITY-MIB", "ciscoUnityNotificationsInfoGroup"),
        ("CISCO-UNITY-MIB", "ciscoUnityNotificationsGroup"),
        ("CISCO-UNITY-MIB", "ciscoUnityLicInfoGroup"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortInfoGroup"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortInfoGroup2"),
        ("CISCO-UNITY-MIB", "ciscoUnityPortInfoGroup3"))
)
if mibBuilder.loadTexts:
    ciscoUnityMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoUnityMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco Unity MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-UNITY-MIB",
    **{"CiscoUnityIndex": CiscoUnityIndex,
       "CiscoUnityServerStatus": CiscoUnityServerStatus,
       "ciscoUnityMIB": ciscoUnityMIB,
       "ciscoUnityMIBNotifs": ciscoUnityMIBNotifs,
       "ciscoUnityMonitoredEvent": ciscoUnityMonitoredEvent,
       "ciscoUnityMIBObjects": ciscoUnityMIBObjects,
       "ciscoUnityGeneralInfo": ciscoUnityGeneralInfo,
       "ciscoUnityTable": ciscoUnityTable,
       "ciscoUnityEntry": ciscoUnityEntry,
       "ciscoUnityIndex": ciscoUnityIndex,
       "ciscoUnityName": ciscoUnityName,
       "ciscoUnityVersion": ciscoUnityVersion,
       "ciscoUnityPortTable": ciscoUnityPortTable,
       "ciscoUnityPortEntry": ciscoUnityPortEntry,
       "ciscoUnityPortIndex": ciscoUnityPortIndex,
       "ciscoUnityPortNumber": ciscoUnityPortNumber,
       "ciscoUnityPortIntegration": ciscoUnityPortIntegration,
       "ciscoUnityPortExtension": ciscoUnityPortExtension,
       "ciscoUnityPortEnabled": ciscoUnityPortEnabled,
       "ciscoUnityPortAnswerCalls": ciscoUnityPortAnswerCalls,
       "ciscoUnityPortMessageNotif": ciscoUnityPortMessageNotif,
       "ciscoUnityPortDialoutMWI": ciscoUnityPortDialoutMWI,
       "ciscoUnityPortAMISDelivery": ciscoUnityPortAMISDelivery,
       "ciscoUnityPortTRAPConnection": ciscoUnityPortTRAPConnection,
       "ciscoUnityPortActivity": ciscoUnityPortActivity,
       "ciscoUnityPortObjectId": ciscoUnityPortObjectId,
       "ciscoUnityGlobalInfo": ciscoUnityGlobalInfo,
       "ciscoUnityServerState": ciscoUnityServerState,
       "ciscoUnityPorts": ciscoUnityPorts,
       "ciscoUnityPortsActive": ciscoUnityPortsActive,
       "ciscoUnityPortsInbound": ciscoUnityPortsInbound,
       "ciscoUnityPortsInboundActive": ciscoUnityPortsInboundActive,
       "ciscoUnityPortsOutbound": ciscoUnityPortsOutbound,
       "ciscoUnityPortsOutboundActive": ciscoUnityPortsOutboundActive,
       "ciscoUnityLicLanguagesMax": ciscoUnityLicLanguagesMax,
       "ciscoUnityLicTTSSessionsMax": ciscoUnityLicTTSSessionsMax,
       "ciscoUnityLicSubscribersMax": ciscoUnityLicSubscribersMax,
       "ciscoUnityLicUMSubscribersMax": ciscoUnityLicUMSubscribersMax,
       "ciscoUnityLicVMISubscribersMax": ciscoUnityLicVMISubscribersMax,
       "ciscoUnityLicVoicePortsMax": ciscoUnityLicVoicePortsMax,
       "ciscoUnityLicBridgeSessionsMax": ciscoUnityLicBridgeSessionsMax,
       "ciscoUnityLicAMISIsLicensed": ciscoUnityLicAMISIsLicensed,
       "ciscoUnityLicMaxMsgRecLenIsLic": ciscoUnityLicMaxMsgRecLenIsLic,
       "ciscoUnityLicPoolingIsEnabled": ciscoUnityLicPoolingIsEnabled,
       "ciscoUnityLicVPIMIsLicensed": ciscoUnityLicVPIMIsLicensed,
       "ciscoUnityLicPrimaryServerIsLic": ciscoUnityLicPrimaryServerIsLic,
       "ciscoUnityLicSecondServerIsLic": ciscoUnityLicSecondServerIsLic,
       "ciscoUnityLicUtilSecondServer": ciscoUnityLicUtilSecondServer,
       "ciscoUnityLicUtilSubs": ciscoUnityLicUtilSubs,
       "ciscoUnityLicUtilVMISubs": ciscoUnityLicUtilVMISubs,
       "ciscoUnityNotificationsInfo": ciscoUnityNotificationsInfo,
       "ciscoUnityEventType": ciscoUnityEventType,
       "ciscoUnityEventSource": ciscoUnityEventSource,
       "ciscoUnityEventCategory": ciscoUnityEventCategory,
       "ciscoUnityEventId": ciscoUnityEventId,
       "ciscoUnityEventDate": ciscoUnityEventDate,
       "ciscoUnityEventUser": ciscoUnityEventUser,
       "ciscoUnityEventComputer": ciscoUnityEventComputer,
       "ciscoUnityEventDescription": ciscoUnityEventDescription,
       "ciscoUnityEventEMSNotes": ciscoUnityEventEMSNotes,
       "ciscoUnityMIBConform": ciscoUnityMIBConform,
       "ciscoUnityMIBCompliances": ciscoUnityMIBCompliances,
       "ciscoUnityMIBCompliance": ciscoUnityMIBCompliance,
       "ciscoUnityMIBComplianceRev1": ciscoUnityMIBComplianceRev1,
       "ciscoUnityMIBGroups": ciscoUnityMIBGroups,
       "ciscoUnityInfoGroup": ciscoUnityInfoGroup,
       "ciscoUnityPortInfoGroup": ciscoUnityPortInfoGroup,
       "ciscoUnityNotificationsInfoGroup": ciscoUnityNotificationsInfoGroup,
       "ciscoUnityNotificationsGroup": ciscoUnityNotificationsGroup,
       "ciscoUnityLicInfoGroup": ciscoUnityLicInfoGroup,
       "ciscoUnityPortInfoGroup2": ciscoUnityPortInfoGroup2,
       "ciscoUnityPortInfoGroup3": ciscoUnityPortInfoGroup3}
)
