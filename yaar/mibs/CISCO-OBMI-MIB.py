# SNMP MIB module (CISCO-OBMI-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-OBMI-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:54:12 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoObmiMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 698)
)
if mibBuilder.loadTexts:
    ciscoObmiMIB.setRevisions(
        ("2009-05-28 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoObmiMIB.setLastUpdated("200905280000Z")
if mibBuilder.loadTexts:
    ciscoObmiMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoObmiMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-obmi@cisco.com")
if mibBuilder.loadTexts:
    ciscoObmiMIB.setDescription("The On-Board Management Interface (OBMI) provides an out-of-band communications channel (in Cisco terms: a console port), that is capable of running on various low-speed to high-speed satellite telemetry busses, such as the m500 bus. OBMI is similar to SNMP in principle and function, in that it allows 'getting' data from or 'setting' configurations in a device, however, OBMI is functional regardless of the software state of the device. It must be so, because OBMI is the primary control mechanism for a device operating in the harsh environment of space. OBMI transports command messages that originate from the ground to a device in space and transports telemetry messages that originate from that device in space to the ground. The OBMI application is divided into three conceptual layers: 1. The OBMI application layer which concerns operating system subsystems and their associated command and telemetry messages. 2. A FRAMING layer which formats the OBMI messages into frames that are suitable for transport over a specific spacecraft bus. 3. The PHY (physical) layer which handles sending and receiving the frames over the physical media. Counts associated with the success or failure of these various transport layers are reported by this MIB. GLOSSARY command : data that goes from the ground to the device in space frame : OBMI messages are broken into frames to be sent by the physical bus or reassembled from the bus to be sent to the OBMI subsystem m500 : A particular space command/telemetry bus message : fully assembled set of frames that make up commands or telemetry. The topmost OBMI layer of the OBMI subsystem operates with messages OBMI : On-board Management Interface telemetry : data that goes from the device in space to the ground word : a collection of bits, sized for the particular bus ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoObmiMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoObmiMIBNotifs = _CiscoObmiMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 0)
)
_CiscoObmiMIBObjects_ObjectIdentity = ObjectIdentity
ciscoObmiMIBObjects = _CiscoObmiMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1)
)
_CObmiTransportTable_Object = MibTable
cObmiTransportTable = _CObmiTransportTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2)
)
if mibBuilder.loadTexts:
    cObmiTransportTable.setStatus("current")
if mibBuilder.loadTexts:
    cObmiTransportTable.setDescription("This table provides the statistics, in the form of counters associated with the transport of OBMI over one or more busses. At startup, all entries in this table are set up by the OBMI subsystem.")
_CObmiTransportEntry_Object = MibTableRow
cObmiTransportEntry = _CObmiTransportEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1)
)
cObmiTransportEntry.setIndexNames(
    (0, "CISCO-OBMI-MIB", "cObmiBusID"),
)
if mibBuilder.loadTexts:
    cObmiTransportEntry.setStatus("current")
if mibBuilder.loadTexts:
    cObmiTransportEntry.setDescription("Each entry represents a row in cObmiTransportTable and corresponds to the statistics for a particular transport bus.")


class _CObmiBusID_Type(Unsigned32):
    """Custom type cObmiBusID based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CObmiBusID_Type.__name__ = "Unsigned32"
_CObmiBusID_Object = MibTableColumn
cObmiBusID = _CObmiBusID_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 1),
    _CObmiBusID_Type()
)
cObmiBusID.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cObmiBusID.setStatus("current")
if mibBuilder.loadTexts:
    cObmiBusID.setDescription("This object uniquely indentifies a particular OBMI transport bus.")
_CObmiBusName_Type = DisplayString
_CObmiBusName_Object = MibTableColumn
cObmiBusName = _CObmiBusName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 2),
    _CObmiBusName_Type()
)
cObmiBusName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiBusName.setStatus("current")
if mibBuilder.loadTexts:
    cObmiBusName.setDescription("This object indicates the name of the OBMI transport bus.")
_CObmiCommandRx_Type = Counter32
_CObmiCommandRx_Object = MibTableColumn
cObmiCommandRx = _CObmiCommandRx_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 3),
    _CObmiCommandRx_Type()
)
cObmiCommandRx.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiCommandRx.setStatus("current")
if mibBuilder.loadTexts:
    cObmiCommandRx.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiCommandRx.setDescription("This object indicates the total number of commands received by the OBMI subsystem.")
_CObmiCommandProcessedTotal_Type = Counter32
_CObmiCommandProcessedTotal_Object = MibTableColumn
cObmiCommandProcessedTotal = _CObmiCommandProcessedTotal_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 4),
    _CObmiCommandProcessedTotal_Type()
)
cObmiCommandProcessedTotal.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiCommandProcessedTotal.setStatus("current")
if mibBuilder.loadTexts:
    cObmiCommandProcessedTotal.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiCommandProcessedTotal.setDescription("This object indicates the total number of commands successfully processed by the OBMI subsystem.")
_CObmiCommandGets_Type = Counter32
_CObmiCommandGets_Object = MibTableColumn
cObmiCommandGets = _CObmiCommandGets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 5),
    _CObmiCommandGets_Type()
)
cObmiCommandGets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiCommandGets.setStatus("current")
if mibBuilder.loadTexts:
    cObmiCommandGets.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiCommandGets.setDescription("This object indicates the total number of 'get' commands processed by the OBMI subsystem. A 'get' command requests information from the device that the OBMI subsystem resides on and is different from an SNMP 'get'.")
_CObmiCommandSets_Type = Counter32
_CObmiCommandSets_Object = MibTableColumn
cObmiCommandSets = _CObmiCommandSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 6),
    _CObmiCommandSets_Type()
)
cObmiCommandSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiCommandSets.setStatus("current")
if mibBuilder.loadTexts:
    cObmiCommandSets.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiCommandSets.setDescription("This object indicates the total number of 'set' commands processed by the OBMI subsystem. A 'set' command changes information ON the device that the OBMI subsystem resides on and is different from and SNMP 'set'.")
_CObmiCommandProcessedInvalid_Type = Counter32
_CObmiCommandProcessedInvalid_Object = MibTableColumn
cObmiCommandProcessedInvalid = _CObmiCommandProcessedInvalid_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 7),
    _CObmiCommandProcessedInvalid_Type()
)
cObmiCommandProcessedInvalid.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiCommandProcessedInvalid.setStatus("current")
if mibBuilder.loadTexts:
    cObmiCommandProcessedInvalid.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiCommandProcessedInvalid.setDescription("This object indicates the total number of commands that the OBMI subsystem interpreted as not fully conforming to the formatting requirements and therefore considered invalid.")
_CObmiCommandPending_Type = Gauge32
_CObmiCommandPending_Object = MibTableColumn
cObmiCommandPending = _CObmiCommandPending_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 8),
    _CObmiCommandPending_Type()
)
cObmiCommandPending.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiCommandPending.setStatus("current")
if mibBuilder.loadTexts:
    cObmiCommandPending.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiCommandPending.setDescription("This object indicates the total number of commands that are awaiting processing by the OBMI subsystem.")
_CObmiCommandDropped_Type = Counter32
_CObmiCommandDropped_Object = MibTableColumn
cObmiCommandDropped = _CObmiCommandDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 9),
    _CObmiCommandDropped_Type()
)
cObmiCommandDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiCommandDropped.setStatus("current")
if mibBuilder.loadTexts:
    cObmiCommandDropped.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiCommandDropped.setDescription("This object indicates the total number of commands that the OBMI subsystem did not recognize and therefore dropped.")
_CObmiTelemetrySent_Type = Counter32
_CObmiTelemetrySent_Object = MibTableColumn
cObmiTelemetrySent = _CObmiTelemetrySent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 10),
    _CObmiTelemetrySent_Type()
)
cObmiTelemetrySent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiTelemetrySent.setStatus("current")
if mibBuilder.loadTexts:
    cObmiTelemetrySent.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiTelemetrySent.setDescription("This object indicates the total count of telemetry messages that were sent by the OBMI subsystem.")
_CObmiTelemetryDemandSent_Type = Counter32
_CObmiTelemetryDemandSent_Object = MibTableColumn
cObmiTelemetryDemandSent = _CObmiTelemetryDemandSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 11),
    _CObmiTelemetryDemandSent_Type()
)
cObmiTelemetryDemandSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiTelemetryDemandSent.setStatus("current")
if mibBuilder.loadTexts:
    cObmiTelemetryDemandSent.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiTelemetryDemandSent.setDescription("This object indicates the total count of telemetry messages that were sent by the OBMI subsystem, but only upon commanded 'gets' to the OBMI subsystem. This number excludes telemetry messages that were automatically sent by heartbeats.")
_CObmiTelemetryPending_Type = Gauge32
_CObmiTelemetryPending_Object = MibTableColumn
cObmiTelemetryPending = _CObmiTelemetryPending_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 2, 1, 12),
    _CObmiTelemetryPending_Type()
)
cObmiTelemetryPending.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiTelemetryPending.setStatus("current")
if mibBuilder.loadTexts:
    cObmiTelemetryPending.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiTelemetryPending.setDescription("This object indicates the total number of of telemetry messages waiting to be sent to the ground from the OBMI subsystem.")
_CObmiTransportHeartBeatTable_Object = MibTable
cObmiTransportHeartBeatTable = _CObmiTransportHeartBeatTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 3)
)
if mibBuilder.loadTexts:
    cObmiTransportHeartBeatTable.setStatus("current")
if mibBuilder.loadTexts:
    cObmiTransportHeartBeatTable.setDescription("This table lists the number of heartbeats sent and the number pending by the OBMI subsystem by port number for a particular bus. At startup, all entries in this table are set up by the OBMI subsystem.")
_CObmiTransportHeartBeatEntry_Object = MibTableRow
cObmiTransportHeartBeatEntry = _CObmiTransportHeartBeatEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 3, 1)
)
cObmiTransportHeartBeatEntry.setIndexNames(
    (0, "CISCO-OBMI-MIB", "cObmiBusID"),
    (0, "CISCO-OBMI-MIB", "cObmiHeartBeatPort"),
)
if mibBuilder.loadTexts:
    cObmiTransportHeartBeatEntry.setStatus("current")
if mibBuilder.loadTexts:
    cObmiTransportHeartBeatEntry.setDescription("Each entry represents a row in cObmiTransportHearBeatTable and identifies heartbeat- related statistics.")


class _CObmiHeartBeatPort_Type(Unsigned32):
    """Custom type cObmiHeartBeatPort based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 1000),
    )


_CObmiHeartBeatPort_Type.__name__ = "Unsigned32"
_CObmiHeartBeatPort_Object = MibTableColumn
cObmiHeartBeatPort = _CObmiHeartBeatPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 3, 1, 1),
    _CObmiHeartBeatPort_Type()
)
cObmiHeartBeatPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cObmiHeartBeatPort.setStatus("current")
if mibBuilder.loadTexts:
    cObmiHeartBeatPort.setDescription("This object, along with cObmiBusID uniquely identifies heartbeat-related statistics.")
_CObmiHeartBeatSent_Type = Counter32
_CObmiHeartBeatSent_Object = MibTableColumn
cObmiHeartBeatSent = _CObmiHeartBeatSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 3, 1, 2),
    _CObmiHeartBeatSent_Type()
)
cObmiHeartBeatSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiHeartBeatSent.setStatus("current")
if mibBuilder.loadTexts:
    cObmiHeartBeatSent.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiHeartBeatSent.setDescription("This object indicates the total number of hearbeats sent.")
_CObmiHeartBeatPending_Type = Gauge32
_CObmiHeartBeatPending_Object = MibTableColumn
cObmiHeartBeatPending = _CObmiHeartBeatPending_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 3, 1, 3),
    _CObmiHeartBeatPending_Type()
)
cObmiHeartBeatPending.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiHeartBeatPending.setStatus("current")
if mibBuilder.loadTexts:
    cObmiHeartBeatPending.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiHeartBeatPending.setDescription("This object indicates the total number of heartbeats waiting in the queue ready to be sent.")
_CObmiM500FramingTable_Object = MibTable
cObmiM500FramingTable = _CObmiM500FramingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4)
)
if mibBuilder.loadTexts:
    cObmiM500FramingTable.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500FramingTable.setDescription("This table lists the statistics associated with the 'framing-layer' of logical organization for the m500 bus used to transport OBMI. The frame size for m500 is 32 bits. At startup, all entries in this table are set up by the OBMI subsystem.")
_CObmiM500FramingEntry_Object = MibTableRow
cObmiM500FramingEntry = _CObmiM500FramingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1)
)
cObmiM500FramingEntry.setIndexNames(
    (0, "CISCO-OBMI-MIB", "cObmiBusID"),
)
if mibBuilder.loadTexts:
    cObmiM500FramingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500FramingEntry.setDescription("Each entry represents an entry in the cObmiM500FramingTable and corresponds to the statistics associated with the framing for an 'm500' bus used to transport OBMI.")
_CObmiM500RxFrames_Type = Counter32
_CObmiM500RxFrames_Object = MibTableColumn
cObmiM500RxFrames = _CObmiM500RxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 1),
    _CObmiM500RxFrames_Type()
)
cObmiM500RxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500RxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500RxFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500RxFrames.setDescription("This object indicates the total number of m500 frames received.")
_CObmiM500RxBytes_Type = Counter32
_CObmiM500RxBytes_Object = MibTableColumn
cObmiM500RxBytes = _CObmiM500RxBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 2),
    _CObmiM500RxBytes_Type()
)
cObmiM500RxBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500RxBytes.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500RxBytes.setUnits("Bytes")
if mibBuilder.loadTexts:
    cObmiM500RxBytes.setDescription("This object indicates the total number of m500 bytes received.")
_CObmiM500RxAbortFrames_Type = Counter32
_CObmiM500RxAbortFrames_Object = MibTableColumn
cObmiM500RxAbortFrames = _CObmiM500RxAbortFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 3),
    _CObmiM500RxAbortFrames_Type()
)
cObmiM500RxAbortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500RxAbortFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500RxAbortFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500RxAbortFrames.setDescription("This object indicates the total number of received m500 frames aborted.")
_CObmiM500RxEchoFrames_Type = Counter32
_CObmiM500RxEchoFrames_Object = MibTableColumn
cObmiM500RxEchoFrames = _CObmiM500RxEchoFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 4),
    _CObmiM500RxEchoFrames_Type()
)
cObmiM500RxEchoFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500RxEchoFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500RxEchoFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500RxEchoFrames.setDescription("This object indicates the total number of m500 echo frames received.")
_CObmiM500RxResetFrames_Type = Counter32
_CObmiM500RxResetFrames_Object = MibTableColumn
cObmiM500RxResetFrames = _CObmiM500RxResetFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 5),
    _CObmiM500RxResetFrames_Type()
)
cObmiM500RxResetFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500RxResetFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500RxResetFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500RxResetFrames.setDescription("This object indicates the total number of m500 reset frames received.")
_CObmiM500RxTransportErrFrames_Type = Counter32
_CObmiM500RxTransportErrFrames_Object = MibTableColumn
cObmiM500RxTransportErrFrames = _CObmiM500RxTransportErrFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 6),
    _CObmiM500RxTransportErrFrames_Type()
)
cObmiM500RxTransportErrFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500RxTransportErrFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500RxTransportErrFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500RxTransportErrFrames.setDescription("This object indicates the total number of errored m500 transport frames received.")
_CObmiM500RxUnknownOpFrames_Type = Counter32
_CObmiM500RxUnknownOpFrames_Object = MibTableColumn
cObmiM500RxUnknownOpFrames = _CObmiM500RxUnknownOpFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 7),
    _CObmiM500RxUnknownOpFrames_Type()
)
cObmiM500RxUnknownOpFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500RxUnknownOpFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500RxUnknownOpFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500RxUnknownOpFrames.setDescription("This object indicates the total number of m500 frames with unknown operation codes received.")
_CObmiM500TxFrames_Type = Counter32
_CObmiM500TxFrames_Object = MibTableColumn
cObmiM500TxFrames = _CObmiM500TxFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 8),
    _CObmiM500TxFrames_Type()
)
cObmiM500TxFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TxFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TxFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500TxFrames.setDescription("This object indicates the total number of m500 frames transmitted.")
_CObmiM500TxBytes_Type = Counter32
_CObmiM500TxBytes_Object = MibTableColumn
cObmiM500TxBytes = _CObmiM500TxBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 9),
    _CObmiM500TxBytes_Type()
)
cObmiM500TxBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TxBytes.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TxBytes.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500TxBytes.setDescription("This object indicates the total number of m500 bytes transmitted.")
_CObmiM500TxAbortFrames_Type = Counter32
_CObmiM500TxAbortFrames_Object = MibTableColumn
cObmiM500TxAbortFrames = _CObmiM500TxAbortFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 10),
    _CObmiM500TxAbortFrames_Type()
)
cObmiM500TxAbortFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TxAbortFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TxAbortFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500TxAbortFrames.setDescription("This object indicates the total number of aborted m500 frames transmitted.")
_CObmiM500TxEchoFrames_Type = Counter32
_CObmiM500TxEchoFrames_Object = MibTableColumn
cObmiM500TxEchoFrames = _CObmiM500TxEchoFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 11),
    _CObmiM500TxEchoFrames_Type()
)
cObmiM500TxEchoFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TxEchoFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TxEchoFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500TxEchoFrames.setDescription("This object indicates the total number of m500 echo frames transmitted.")
_CObmiM500TxTransportErrFrames_Type = Counter32
_CObmiM500TxTransportErrFrames_Object = MibTableColumn
cObmiM500TxTransportErrFrames = _CObmiM500TxTransportErrFrames_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 12),
    _CObmiM500TxTransportErrFrames_Type()
)
cObmiM500TxTransportErrFrames.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TxTransportErrFrames.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TxTransportErrFrames.setUnits("Frames")
if mibBuilder.loadTexts:
    cObmiM500TxTransportErrFrames.setDescription("This object indicates the total number of m500 transport frames transmitted with error.")
_CObmiM500RxQOverRun_Type = Counter32
_CObmiM500RxQOverRun_Object = MibTableColumn
cObmiM500RxQOverRun = _CObmiM500RxQOverRun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 13),
    _CObmiM500RxQOverRun_Type()
)
cObmiM500RxQOverRun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500RxQOverRun.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500RxQOverRun.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiM500RxQOverRun.setDescription("This object indicates the total number of control queue overruns transmitted.")
_CObmiM500TxQ0UnderRun_Type = Counter32
_CObmiM500TxQ0UnderRun_Object = MibTableColumn
cObmiM500TxQ0UnderRun = _CObmiM500TxQ0UnderRun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 14),
    _CObmiM500TxQ0UnderRun_Type()
)
cObmiM500TxQ0UnderRun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TxQ0UnderRun.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TxQ0UnderRun.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiM500TxQ0UnderRun.setDescription("This object indicates the total number of underruns transmitted from queue number 0.")
_CObmiM500TxQ1UnderRun_Type = Counter32
_CObmiM500TxQ1UnderRun_Object = MibTableColumn
cObmiM500TxQ1UnderRun = _CObmiM500TxQ1UnderRun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 15),
    _CObmiM500TxQ1UnderRun_Type()
)
cObmiM500TxQ1UnderRun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TxQ1UnderRun.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TxQ1UnderRun.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiM500TxQ1UnderRun.setDescription("This object indicates the total number of underruns transmitted from queue number 1.")
_CObmiM500TxCtlQOverRun_Type = Counter32
_CObmiM500TxCtlQOverRun_Object = MibTableColumn
cObmiM500TxCtlQOverRun = _CObmiM500TxCtlQOverRun_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 4, 1, 16),
    _CObmiM500TxCtlQOverRun_Type()
)
cObmiM500TxCtlQOverRun.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TxCtlQOverRun.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TxCtlQOverRun.setUnits("Messages")
if mibBuilder.loadTexts:
    cObmiM500TxCtlQOverRun.setDescription("This object indicates the total number of transmit control queue overruns.")
_CObmiM500PhyTable_Object = MibTable
cObmiM500PhyTable = _CObmiM500PhyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5)
)
if mibBuilder.loadTexts:
    cObmiM500PhyTable.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500PhyTable.setDescription("This table lists the statistics associated with the 'physical-layer' of logical organization for the m500 bus used to transport OBMI. At startup, all entries in this table are set up by the OBMI subsystem.")
_CObmiM500PhyEntry_Object = MibTableRow
cObmiM500PhyEntry = _CObmiM500PhyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1)
)
cObmiM500PhyEntry.setIndexNames(
    (0, "CISCO-OBMI-MIB", "cObmiBusID"),
)
if mibBuilder.loadTexts:
    cObmiM500PhyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500PhyEntry.setDescription("Each entry represents an entry in the cObmiM500PhyTable and corresponds to the statistics associated with the physical layer for an 'm500' bus used to transport OBMI. The size of a 'Word' for the m500 bus is 32-bits.")
_CObmiM500BusALOS_Type = TruthValue
_CObmiM500BusALOS_Object = MibTableColumn
cObmiM500BusALOS = _CObmiM500BusALOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 1),
    _CObmiM500BusALOS_Type()
)
cObmiM500BusALOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500BusALOS.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500BusALOS.setDescription("This object indicates whether or not there is a loss of signal on m500 bus A. True : Loss of Signal on m500 bus A. False : No Loss of Signal on m500 bus A.")
_CObmiM500BusBLOS_Type = TruthValue
_CObmiM500BusBLOS_Object = MibTableColumn
cObmiM500BusBLOS = _CObmiM500BusBLOS_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 2),
    _CObmiM500BusBLOS_Type()
)
cObmiM500BusBLOS.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500BusBLOS.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500BusBLOS.setDescription("This object indicates whether or not there is a loss of signal on m500 bus B. True : Loss of Signal on m500 bus B. False : No Loss of Signal on m500 bus B.")


class _CObmiM500LastActiveBus_Type(Bits):
    """Custom type cObmiM500LastActiveBus based on Bits"""
    namedValues = NamedValues(
        *(("a", 0),
          ("b", 1))
    )

_CObmiM500LastActiveBus_Type.__name__ = "Bits"
_CObmiM500LastActiveBus_Object = MibTableColumn
cObmiM500LastActiveBus = _CObmiM500LastActiveBus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 3),
    _CObmiM500LastActiveBus_Type()
)
cObmiM500LastActiveBus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500LastActiveBus.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500LastActiveBus.setDescription("This object indicates which bus was last active: a : m500 bus A was last active b : m500 bus B was last active")
_CObmiM500CommandsRcvd_Type = Counter32
_CObmiM500CommandsRcvd_Object = MibTableColumn
cObmiM500CommandsRcvd = _CObmiM500CommandsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 4),
    _CObmiM500CommandsRcvd_Type()
)
cObmiM500CommandsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500CommandsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500CommandsRcvd.setUnits("Words")
if mibBuilder.loadTexts:
    cObmiM500CommandsRcvd.setDescription("This object indicates the total number of m500 command words received.")
_CObmiM500TelemetrySent_Type = Counter32
_CObmiM500TelemetrySent_Object = MibTableColumn
cObmiM500TelemetrySent = _CObmiM500TelemetrySent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 5),
    _CObmiM500TelemetrySent_Type()
)
cObmiM500TelemetrySent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TelemetrySent.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TelemetrySent.setUnits("Words")
if mibBuilder.loadTexts:
    cObmiM500TelemetrySent.setDescription("This object indicates the total number of m500 telemetry words sent.")
_CObmiM500TelemetryErrs_Type = Counter32
_CObmiM500TelemetryErrs_Object = MibTableColumn
cObmiM500TelemetryErrs = _CObmiM500TelemetryErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 6),
    _CObmiM500TelemetryErrs_Type()
)
cObmiM500TelemetryErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TelemetryErrs.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TelemetryErrs.setUnits("Words")
if mibBuilder.loadTexts:
    cObmiM500TelemetryErrs.setDescription("This object indicates the total number of m500 telemetry words with errors.")
_CObmiM500CommandErrs_Type = Counter32
_CObmiM500CommandErrs_Object = MibTableColumn
cObmiM500CommandErrs = _CObmiM500CommandErrs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 7),
    _CObmiM500CommandErrs_Type()
)
cObmiM500CommandErrs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500CommandErrs.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500CommandErrs.setUnits("Words")
if mibBuilder.loadTexts:
    cObmiM500CommandErrs.setDescription("This object indicates the total number of m500 command words with errors.")
_CObmiM500CommandOverWrts_Type = Counter32
_CObmiM500CommandOverWrts_Object = MibTableColumn
cObmiM500CommandOverWrts = _CObmiM500CommandOverWrts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 8),
    _CObmiM500CommandOverWrts_Type()
)
cObmiM500CommandOverWrts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500CommandOverWrts.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500CommandOverWrts.setUnits("Words")
if mibBuilder.loadTexts:
    cObmiM500CommandOverWrts.setDescription("This object indicates the total number of m500 command words that were overwritten.")
_CObmiM500HWParityErr_Type = TruthValue
_CObmiM500HWParityErr_Object = MibTableColumn
cObmiM500HWParityErr = _CObmiM500HWParityErr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 9),
    _CObmiM500HWParityErr_Type()
)
cObmiM500HWParityErr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500HWParityErr.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500HWParityErr.setDescription("This object indicates whether or not there was a hardwired parity error in the LAST command word received. True : Parity error occurred. False : No parity error occurred.")
_CObmiM500TelemetryReqParityErr_Type = TruthValue
_CObmiM500TelemetryReqParityErr_Object = MibTableColumn
cObmiM500TelemetryReqParityErr = _CObmiM500TelemetryReqParityErr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 10),
    _CObmiM500TelemetryReqParityErr_Type()
)
cObmiM500TelemetryReqParityErr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500TelemetryReqParityErr.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500TelemetryReqParityErr.setDescription("This object indicates whether or not there was a parity error in the LAST telemetry request word received. True : Parity error occurred. False : No parity error occurred.")
_CObmiM500CommandParityErr_Type = TruthValue
_CObmiM500CommandParityErr_Object = MibTableColumn
cObmiM500CommandParityErr = _CObmiM500CommandParityErr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 11),
    _CObmiM500CommandParityErr_Type()
)
cObmiM500CommandParityErr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500CommandParityErr.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500CommandParityErr.setDescription("This object indicates whether or not there was a parity error in the LAST command word received. True : Parity error occurred. False : No parity error occurred.")
_CObmiM500CommandTimeout_Type = TruthValue
_CObmiM500CommandTimeout_Object = MibTableColumn
cObmiM500CommandTimeout = _CObmiM500CommandTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 12),
    _CObmiM500CommandTimeout_Type()
)
cObmiM500CommandTimeout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500CommandTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500CommandTimeout.setDescription("This object indicates whether or not there was a timeout in receiving the LAST command word: True : Timeout occurred. False : Timeout did NOT occur.")
_CObmiM500CommandOverWrt_Type = TruthValue
_CObmiM500CommandOverWrt_Object = MibTableColumn
cObmiM500CommandOverWrt = _CObmiM500CommandOverWrt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 1, 5, 1, 13),
    _CObmiM500CommandOverWrt_Type()
)
cObmiM500CommandOverWrt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cObmiM500CommandOverWrt.setStatus("current")
if mibBuilder.loadTexts:
    cObmiM500CommandOverWrt.setDescription("This object indicates whether or not the last command received was overwritten: True : Command received was overwritten. False : Command received was NOT overwritten.")
_CiscoObmiMIBConform_ObjectIdentity = ObjectIdentity
ciscoObmiMIBConform = _CiscoObmiMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 2)
)
_CiscoObmiMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoObmiMIBCompliances = _CiscoObmiMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 2, 1)
)
_CiscoObmiMIBGroups_ObjectIdentity = ObjectIdentity
ciscoObmiMIBGroups = _CiscoObmiMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 2, 2)
)

# Managed Objects groups

ciscoObmiMIBMainObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 2, 2, 1)
)
ciscoObmiMIBMainObjectGroup.setObjects(
      *(("CISCO-OBMI-MIB", "cObmiBusName"),
        ("CISCO-OBMI-MIB", "cObmiCommandRx"),
        ("CISCO-OBMI-MIB", "cObmiCommandProcessedTotal"),
        ("CISCO-OBMI-MIB", "cObmiCommandGets"),
        ("CISCO-OBMI-MIB", "cObmiCommandSets"),
        ("CISCO-OBMI-MIB", "cObmiCommandProcessedInvalid"),
        ("CISCO-OBMI-MIB", "cObmiCommandPending"),
        ("CISCO-OBMI-MIB", "cObmiCommandDropped"),
        ("CISCO-OBMI-MIB", "cObmiTelemetrySent"),
        ("CISCO-OBMI-MIB", "cObmiTelemetryDemandSent"),
        ("CISCO-OBMI-MIB", "cObmiTelemetryPending"),
        ("CISCO-OBMI-MIB", "cObmiHeartBeatSent"),
        ("CISCO-OBMI-MIB", "cObmiHeartBeatPending"))
)
if mibBuilder.loadTexts:
    ciscoObmiMIBMainObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoObmiMIBMainObjectGroup.setDescription("This is the list of objects required for OBMI.")

ciscoObmiMIBM500ObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 2, 2, 2)
)
ciscoObmiMIBM500ObjectGroup.setObjects(
      *(("CISCO-OBMI-MIB", "cObmiM500RxFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500RxBytes"),
        ("CISCO-OBMI-MIB", "cObmiM500RxAbortFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500RxEchoFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500RxResetFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500RxTransportErrFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500RxUnknownOpFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500TxFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500TxBytes"),
        ("CISCO-OBMI-MIB", "cObmiM500TxAbortFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500TxEchoFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500TxTransportErrFrames"),
        ("CISCO-OBMI-MIB", "cObmiM500RxQOverRun"),
        ("CISCO-OBMI-MIB", "cObmiM500TxQ0UnderRun"),
        ("CISCO-OBMI-MIB", "cObmiM500TxQ1UnderRun"),
        ("CISCO-OBMI-MIB", "cObmiM500TxCtlQOverRun"),
        ("CISCO-OBMI-MIB", "cObmiM500BusALOS"),
        ("CISCO-OBMI-MIB", "cObmiM500BusBLOS"),
        ("CISCO-OBMI-MIB", "cObmiM500LastActiveBus"),
        ("CISCO-OBMI-MIB", "cObmiM500CommandsRcvd"),
        ("CISCO-OBMI-MIB", "cObmiM500TelemetrySent"),
        ("CISCO-OBMI-MIB", "cObmiM500TelemetryErrs"),
        ("CISCO-OBMI-MIB", "cObmiM500CommandErrs"),
        ("CISCO-OBMI-MIB", "cObmiM500HWParityErr"),
        ("CISCO-OBMI-MIB", "cObmiM500CommandOverWrts"),
        ("CISCO-OBMI-MIB", "cObmiM500TelemetryReqParityErr"),
        ("CISCO-OBMI-MIB", "cObmiM500CommandParityErr"),
        ("CISCO-OBMI-MIB", "cObmiM500CommandTimeout"),
        ("CISCO-OBMI-MIB", "cObmiM500CommandOverWrt"))
)
if mibBuilder.loadTexts:
    ciscoObmiMIBM500ObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoObmiMIBM500ObjectGroup.setDescription("This is the list of objects required for m500.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoObmiMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 698, 2, 1, 1)
)
ciscoObmiMIBCompliance.setObjects(
      *(("CISCO-OBMI-MIB", "ciscoObmiMIBMainObjectGroup"),
        ("CISCO-OBMI-MIB", "ciscoObmiMIBM500ObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoObmiMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoObmiMIBCompliance.setDescription("This is a default module-compliance containing default object groups.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-OBMI-MIB",
    **{"ciscoObmiMIB": ciscoObmiMIB,
       "ciscoObmiMIBNotifs": ciscoObmiMIBNotifs,
       "ciscoObmiMIBObjects": ciscoObmiMIBObjects,
       "cObmiTransportTable": cObmiTransportTable,
       "cObmiTransportEntry": cObmiTransportEntry,
       "cObmiBusID": cObmiBusID,
       "cObmiBusName": cObmiBusName,
       "cObmiCommandRx": cObmiCommandRx,
       "cObmiCommandProcessedTotal": cObmiCommandProcessedTotal,
       "cObmiCommandGets": cObmiCommandGets,
       "cObmiCommandSets": cObmiCommandSets,
       "cObmiCommandProcessedInvalid": cObmiCommandProcessedInvalid,
       "cObmiCommandPending": cObmiCommandPending,
       "cObmiCommandDropped": cObmiCommandDropped,
       "cObmiTelemetrySent": cObmiTelemetrySent,
       "cObmiTelemetryDemandSent": cObmiTelemetryDemandSent,
       "cObmiTelemetryPending": cObmiTelemetryPending,
       "cObmiTransportHeartBeatTable": cObmiTransportHeartBeatTable,
       "cObmiTransportHeartBeatEntry": cObmiTransportHeartBeatEntry,
       "cObmiHeartBeatPort": cObmiHeartBeatPort,
       "cObmiHeartBeatSent": cObmiHeartBeatSent,
       "cObmiHeartBeatPending": cObmiHeartBeatPending,
       "cObmiM500FramingTable": cObmiM500FramingTable,
       "cObmiM500FramingEntry": cObmiM500FramingEntry,
       "cObmiM500RxFrames": cObmiM500RxFrames,
       "cObmiM500RxBytes": cObmiM500RxBytes,
       "cObmiM500RxAbortFrames": cObmiM500RxAbortFrames,
       "cObmiM500RxEchoFrames": cObmiM500RxEchoFrames,
       "cObmiM500RxResetFrames": cObmiM500RxResetFrames,
       "cObmiM500RxTransportErrFrames": cObmiM500RxTransportErrFrames,
       "cObmiM500RxUnknownOpFrames": cObmiM500RxUnknownOpFrames,
       "cObmiM500TxFrames": cObmiM500TxFrames,
       "cObmiM500TxBytes": cObmiM500TxBytes,
       "cObmiM500TxAbortFrames": cObmiM500TxAbortFrames,
       "cObmiM500TxEchoFrames": cObmiM500TxEchoFrames,
       "cObmiM500TxTransportErrFrames": cObmiM500TxTransportErrFrames,
       "cObmiM500RxQOverRun": cObmiM500RxQOverRun,
       "cObmiM500TxQ0UnderRun": cObmiM500TxQ0UnderRun,
       "cObmiM500TxQ1UnderRun": cObmiM500TxQ1UnderRun,
       "cObmiM500TxCtlQOverRun": cObmiM500TxCtlQOverRun,
       "cObmiM500PhyTable": cObmiM500PhyTable,
       "cObmiM500PhyEntry": cObmiM500PhyEntry,
       "cObmiM500BusALOS": cObmiM500BusALOS,
       "cObmiM500BusBLOS": cObmiM500BusBLOS,
       "cObmiM500LastActiveBus": cObmiM500LastActiveBus,
       "cObmiM500CommandsRcvd": cObmiM500CommandsRcvd,
       "cObmiM500TelemetrySent": cObmiM500TelemetrySent,
       "cObmiM500TelemetryErrs": cObmiM500TelemetryErrs,
       "cObmiM500CommandErrs": cObmiM500CommandErrs,
       "cObmiM500CommandOverWrts": cObmiM500CommandOverWrts,
       "cObmiM500HWParityErr": cObmiM500HWParityErr,
       "cObmiM500TelemetryReqParityErr": cObmiM500TelemetryReqParityErr,
       "cObmiM500CommandParityErr": cObmiM500CommandParityErr,
       "cObmiM500CommandTimeout": cObmiM500CommandTimeout,
       "cObmiM500CommandOverWrt": cObmiM500CommandOverWrt,
       "ciscoObmiMIBConform": ciscoObmiMIBConform,
       "ciscoObmiMIBCompliances": ciscoObmiMIBCompliances,
       "ciscoObmiMIBCompliance": ciscoObmiMIBCompliance,
       "ciscoObmiMIBGroups": ciscoObmiMIBGroups,
       "ciscoObmiMIBMainObjectGroup": ciscoObmiMIBMainObjectGroup,
       "ciscoObmiMIBM500ObjectGroup": ciscoObmiMIBM500ObjectGroup}
)
