# SNMP MIB module (CISCO-PING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:20 2026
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

(CiscoNetworkAddress,
 CiscoNetworkProtocol) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoNetworkAddress",
    "CiscoNetworkProtocol")

(OwnerString,) = mibBuilder.importSymbols(
    "IF-MIB",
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

ciscoPingMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 16)
)
if mibBuilder.loadTexts:
    ciscoPingMIB.setRevisions(
        ("2001-08-28 00:00",
         "2001-05-14 00:00",
         "1999-10-08 00:00",
         "1994-11-11 00:00",
         "1994-07-22 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPingMIB.setLastUpdated("200108280000Z")
if mibBuilder.loadTexts:
    ciscoPingMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPingMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPingMIB.setDescription("Modified description of ciscoPingAddress object.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoPingMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPingMIBObjects = _CiscoPingMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1)
)
_CiscoPingTable_Object = MibTable
ciscoPingTable = _CiscoPingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoPingTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingTable.setDescription("A table of ping request entries.")
_CiscoPingEntry_Object = MibTableRow
ciscoPingEntry = _CiscoPingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1)
)
ciscoPingEntry.setIndexNames(
    (0, "CISCO-PING-MIB", "ciscoPingSerialNumber"),
)
if mibBuilder.loadTexts:
    ciscoPingEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingEntry.setDescription("A ping request entry. A management station wishing to create an entry should first generate a pseudo-random serial number to be used as the index to this sparse table. The station should then create the associated instance of the row status and row owner objects. It must also, either in the same or in successive PDUs, create the associated instance of the protocol and address objects. It should also modify the default values for the other configuration objects if the defaults are not appropriate. Once the appropriate instance of all the configuration objects have been created, either by an explicit SNMP set request or by default, the row status should be set to active to initiate the request. Note that this entire procedure may be initiated via a single set request which specifies a row status of createAndGo as well as specifies valid values for the non-defaulted configuration objects. Once the ping sequence has been activated, it cannot be stopped -- it will run until the configured number of packets have been sent. Once the sequence completes, the management station should retrieve the values of the status objects of interest, and should then delete the entry. In order to prevent old entries from clogging the table, entries will be aged out, but an entry will never be deleted within 5 minutes of completing.")


class _CiscoPingSerialNumber_Type(Integer32):
    """Custom type ciscoPingSerialNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CiscoPingSerialNumber_Type.__name__ = "Integer32"
_CiscoPingSerialNumber_Object = MibTableColumn
ciscoPingSerialNumber = _CiscoPingSerialNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 1),
    _CiscoPingSerialNumber_Type()
)
ciscoPingSerialNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoPingSerialNumber.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingSerialNumber.setDescription("Object which specifies a unique entry in the ciscoPingTable. A management station wishing to initiate a ping operation should use a pseudo-random value for this object when creating or modifying an instance of a ciscoPingEntry. The RowStatus semantics of the ciscoPingEntryStatus object will prevent access conflicts.")
_CiscoPingProtocol_Type = CiscoNetworkProtocol
_CiscoPingProtocol_Object = MibTableColumn
ciscoPingProtocol = _CiscoPingProtocol_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 2),
    _CiscoPingProtocol_Type()
)
ciscoPingProtocol.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingProtocol.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingProtocol.setDescription("The protocol to use. Once an instance of this object is created, its value can not be changed.")
_CiscoPingAddress_Type = CiscoNetworkAddress
_CiscoPingAddress_Object = MibTableColumn
ciscoPingAddress = _CiscoPingAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 3),
    _CiscoPingAddress_Type()
)
ciscoPingAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingAddress.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingAddress.setDescription("The address of the device to be pinged. An instance of this object cannot be created until the associated instance of ciscoPingProtocol is created.")


class _CiscoPingPacketCount_Type(Integer32):
    """Custom type ciscoPingPacketCount based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CiscoPingPacketCount_Type.__name__ = "Integer32"
_CiscoPingPacketCount_Object = MibTableColumn
ciscoPingPacketCount = _CiscoPingPacketCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 4),
    _CiscoPingPacketCount_Type()
)
ciscoPingPacketCount.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingPacketCount.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingPacketCount.setDescription("Specifies the number of ping packets to send to the target in this sequence.")


class _CiscoPingPacketSize_Type(Integer32):
    """Custom type ciscoPingPacketSize based on Integer32"""
    defaultValue = 100


_CiscoPingPacketSize_Type.__name__ = "Integer32"
_CiscoPingPacketSize_Object = MibTableColumn
ciscoPingPacketSize = _CiscoPingPacketSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 5),
    _CiscoPingPacketSize_Type()
)
ciscoPingPacketSize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingPacketSize.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingPacketSize.setDescription("Specifies the size of ping packets to send to the target in this sequence. The lower and upper boundaries of this object are protocol-dependent. An instance of this object cannot be modified unless the associated instance of ciscoPingProtocol has been created (so as to allow protocol-specific range checking on the new value).")


class _CiscoPingPacketTimeout_Type(Integer32):
    """Custom type ciscoPingPacketTimeout based on Integer32"""
    defaultValue = 2000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600000),
    )


_CiscoPingPacketTimeout_Type.__name__ = "Integer32"
_CiscoPingPacketTimeout_Object = MibTableColumn
ciscoPingPacketTimeout = _CiscoPingPacketTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 6),
    _CiscoPingPacketTimeout_Type()
)
ciscoPingPacketTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingPacketTimeout.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingPacketTimeout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciscoPingPacketTimeout.setDescription("Specifies the amount of time to wait for a response to a transmitted packet before declaring the packet 'dropped.'")


class _CiscoPingDelay_Type(Integer32):
    """Custom type ciscoPingDelay based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 3600000),
    )


_CiscoPingDelay_Type.__name__ = "Integer32"
_CiscoPingDelay_Object = MibTableColumn
ciscoPingDelay = _CiscoPingDelay_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 7),
    _CiscoPingDelay_Type()
)
ciscoPingDelay.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingDelay.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingDelay.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciscoPingDelay.setDescription("Specifies the minimum amount of time to wait before sending the next packet in a sequence after receiving a response or declaring a timeout for a previous packet. The actual delay may be greater due to internal task scheduling.")


class _CiscoPingTrapOnCompletion_Type(TruthValue):
    """Custom type ciscoPingTrapOnCompletion based on TruthValue"""
    defaultValue = 2


_CiscoPingTrapOnCompletion_Type.__name__ = "TruthValue"
_CiscoPingTrapOnCompletion_Object = MibTableColumn
ciscoPingTrapOnCompletion = _CiscoPingTrapOnCompletion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 8),
    _CiscoPingTrapOnCompletion_Type()
)
ciscoPingTrapOnCompletion.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingTrapOnCompletion.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingTrapOnCompletion.setDescription("Specifies whether or not a ciscoPingCompletion trap should be issued on completion of the sequence of pings. If such a trap is desired, it is the responsibility of the management entity to ensure that the SNMP administrative model is configured in such a way as to allow the trap to be delivered.")
_CiscoPingSentPackets_Type = Counter32
_CiscoPingSentPackets_Object = MibTableColumn
ciscoPingSentPackets = _CiscoPingSentPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 9),
    _CiscoPingSentPackets_Type()
)
ciscoPingSentPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoPingSentPackets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingSentPackets.setDescription("The number of ping packets that have been sent to the target in this sequence.")
_CiscoPingReceivedPackets_Type = Counter32
_CiscoPingReceivedPackets_Object = MibTableColumn
ciscoPingReceivedPackets = _CiscoPingReceivedPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 10),
    _CiscoPingReceivedPackets_Type()
)
ciscoPingReceivedPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoPingReceivedPackets.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingReceivedPackets.setDescription("The number of ping packets that have been received from the target in this sequence.")
_CiscoPingMinRtt_Type = Integer32
_CiscoPingMinRtt_Object = MibTableColumn
ciscoPingMinRtt = _CiscoPingMinRtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 11),
    _CiscoPingMinRtt_Type()
)
ciscoPingMinRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoPingMinRtt.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingMinRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciscoPingMinRtt.setDescription("The minimum round trip time of all the packets that have been sent in this sequence. This object will not be created until the first ping response in a sequence is received.")
_CiscoPingAvgRtt_Type = Integer32
_CiscoPingAvgRtt_Object = MibTableColumn
ciscoPingAvgRtt = _CiscoPingAvgRtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 12),
    _CiscoPingAvgRtt_Type()
)
ciscoPingAvgRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoPingAvgRtt.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingAvgRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciscoPingAvgRtt.setDescription("The average round trip time of all the packets that have been sent in this sequence. This object will not be created until the first ping response in a sequence is received.")
_CiscoPingMaxRtt_Type = Integer32
_CiscoPingMaxRtt_Object = MibTableColumn
ciscoPingMaxRtt = _CiscoPingMaxRtt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 13),
    _CiscoPingMaxRtt_Type()
)
ciscoPingMaxRtt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoPingMaxRtt.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingMaxRtt.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciscoPingMaxRtt.setDescription("The maximum round trip time of all the packets that have been sent in this sequence. This object will not be created until the first ping response in a sequence is received.")
_CiscoPingCompleted_Type = TruthValue
_CiscoPingCompleted_Object = MibTableColumn
ciscoPingCompleted = _CiscoPingCompleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 14),
    _CiscoPingCompleted_Type()
)
ciscoPingCompleted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoPingCompleted.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingCompleted.setDescription("Set to true when all the packets in this sequence have been either responded to or timed out.")
_CiscoPingEntryOwner_Type = OwnerString
_CiscoPingEntryOwner_Object = MibTableColumn
ciscoPingEntryOwner = _CiscoPingEntryOwner_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 15),
    _CiscoPingEntryOwner_Type()
)
ciscoPingEntryOwner.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingEntryOwner.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingEntryOwner.setDescription("The entity that configured this entry.")
_CiscoPingEntryStatus_Type = RowStatus
_CiscoPingEntryStatus_Object = MibTableColumn
ciscoPingEntryStatus = _CiscoPingEntryStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 16),
    _CiscoPingEntryStatus_Type()
)
ciscoPingEntryStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingEntryStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingEntryStatus.setDescription("The status of this table entry. Once the entry status is set to active, the associate entry cannot be modified until the sequence completes (ciscoPingCompleted is true).")


class _CiscoPingVrfName_Type(OctetString):
    """Custom type ciscoPingVrfName based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 32),
    )


_CiscoPingVrfName_Type.__name__ = "OctetString"
_CiscoPingVrfName_Object = MibTableColumn
ciscoPingVrfName = _CiscoPingVrfName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 1, 1, 1, 17),
    _CiscoPingVrfName_Type()
)
ciscoPingVrfName.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ciscoPingVrfName.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingVrfName.setDescription("This field is used to specify the VPN name in which the ping will be used. For regular ping this field should not be configured. The agent will use this field to identify the VPN routing Table for this ping. This is the same ascii string used in the CLI to refer to this VPN. ")
_CiscoPingMIBTrapPrefix_ObjectIdentity = ObjectIdentity
ciscoPingMIBTrapPrefix = _CiscoPingMIBTrapPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 2)
)
_CiscoPingMIBTraps_ObjectIdentity = ObjectIdentity
ciscoPingMIBTraps = _CiscoPingMIBTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 2, 0)
)
_CiscoPingMIBConformance_ObjectIdentity = ObjectIdentity
ciscoPingMIBConformance = _CiscoPingMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 3)
)
_CiscoPingMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPingMIBCompliances = _CiscoPingMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 3, 1)
)
_CiscoPingMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPingMIBGroups = _CiscoPingMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 3, 2)
)

# Managed Objects groups

ciscoPingMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 3, 2, 1)
)
ciscoPingMIBGroup.setObjects(
      *(("CISCO-PING-MIB", "ciscoPingProtocol"),
        ("CISCO-PING-MIB", "ciscoPingAddress"),
        ("CISCO-PING-MIB", "ciscoPingPacketCount"),
        ("CISCO-PING-MIB", "ciscoPingPacketSize"),
        ("CISCO-PING-MIB", "ciscoPingPacketTimeout"),
        ("CISCO-PING-MIB", "ciscoPingDelay"),
        ("CISCO-PING-MIB", "ciscoPingTrapOnCompletion"),
        ("CISCO-PING-MIB", "ciscoPingSentPackets"),
        ("CISCO-PING-MIB", "ciscoPingReceivedPackets"),
        ("CISCO-PING-MIB", "ciscoPingMinRtt"),
        ("CISCO-PING-MIB", "ciscoPingAvgRtt"),
        ("CISCO-PING-MIB", "ciscoPingMaxRtt"),
        ("CISCO-PING-MIB", "ciscoPingCompleted"),
        ("CISCO-PING-MIB", "ciscoPingEntryOwner"),
        ("CISCO-PING-MIB", "ciscoPingEntryStatus"))
)
if mibBuilder.loadTexts:
    ciscoPingMIBGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    ciscoPingMIBGroup.setDescription("A collection of objects providing ping (echo) ability to a Cisco agent.")

ciscoPingMIBGroupVpn = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 3, 2, 2)
)
ciscoPingMIBGroupVpn.setObjects(
      *(("CISCO-PING-MIB", "ciscoPingProtocol"),
        ("CISCO-PING-MIB", "ciscoPingAddress"),
        ("CISCO-PING-MIB", "ciscoPingPacketCount"),
        ("CISCO-PING-MIB", "ciscoPingPacketSize"),
        ("CISCO-PING-MIB", "ciscoPingPacketTimeout"),
        ("CISCO-PING-MIB", "ciscoPingDelay"),
        ("CISCO-PING-MIB", "ciscoPingTrapOnCompletion"),
        ("CISCO-PING-MIB", "ciscoPingSentPackets"),
        ("CISCO-PING-MIB", "ciscoPingReceivedPackets"),
        ("CISCO-PING-MIB", "ciscoPingMinRtt"),
        ("CISCO-PING-MIB", "ciscoPingAvgRtt"),
        ("CISCO-PING-MIB", "ciscoPingMaxRtt"),
        ("CISCO-PING-MIB", "ciscoPingCompleted"),
        ("CISCO-PING-MIB", "ciscoPingEntryOwner"),
        ("CISCO-PING-MIB", "ciscoPingEntryStatus"),
        ("CISCO-PING-MIB", "ciscoPingVrfName"))
)
if mibBuilder.loadTexts:
    ciscoPingMIBGroupVpn.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPingMIBGroupVpn.setDescription("A collection of objects providing ping (echo) ability to a Cisco agent.")


# Notification objects

ciscoPingCompletion = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 2, 0, 1)
)
ciscoPingCompletion.setObjects(
      *(("CISCO-PING-MIB", "ciscoPingCompleted"),
        ("CISCO-PING-MIB", "ciscoPingSentPackets"),
        ("CISCO-PING-MIB", "ciscoPingReceivedPackets"))
)
if mibBuilder.loadTexts:
    ciscoPingCompletion.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPingCompletion.setDescription("A ciscoPingCompleted trap is sent at the completion of a sequence of pings if such a trap was requested when the sequence was initiated. In addition to the above listed objects (which are always present), the message will contain the following objects if any responses were received: ciscoPingMinRtt ciscoPingAvgRtt ciscoPingMaxRtt It will also contain the following object if the ping is to a VPN address: ciscoPingVrfName")


# Notifications groups

ciscoPingMIBNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 3, 2, 3)
)
ciscoPingMIBNotificationGroup.setObjects(
    ("CISCO-PING-MIB", "ciscoPingCompletion")
)
if mibBuilder.loadTexts:
    ciscoPingMIBNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPingMIBNotificationGroup.setDescription("Set of notifications implemented in this module.")


# Agent capabilities


# Module compliance

ciscoPingMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 3, 1, 1)
)
ciscoPingMIBCompliance.setObjects(
    ("CISCO-PING-MIB", "ciscoPingMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoPingMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    ciscoPingMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Ping MIB")

ciscoPingMIBComplianceVpn = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 16, 3, 1, 2)
)
ciscoPingMIBComplianceVpn.setObjects(
    ("CISCO-PING-MIB", "ciscoPingMIBGroupVpn")
)
if mibBuilder.loadTexts:
    ciscoPingMIBComplianceVpn.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPingMIBComplianceVpn.setDescription("The compliance statement for entities which implement the Cisco Ping MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PING-MIB",
    **{"ciscoPingMIB": ciscoPingMIB,
       "ciscoPingMIBObjects": ciscoPingMIBObjects,
       "ciscoPingTable": ciscoPingTable,
       "ciscoPingEntry": ciscoPingEntry,
       "ciscoPingSerialNumber": ciscoPingSerialNumber,
       "ciscoPingProtocol": ciscoPingProtocol,
       "ciscoPingAddress": ciscoPingAddress,
       "ciscoPingPacketCount": ciscoPingPacketCount,
       "ciscoPingPacketSize": ciscoPingPacketSize,
       "ciscoPingPacketTimeout": ciscoPingPacketTimeout,
       "ciscoPingDelay": ciscoPingDelay,
       "ciscoPingTrapOnCompletion": ciscoPingTrapOnCompletion,
       "ciscoPingSentPackets": ciscoPingSentPackets,
       "ciscoPingReceivedPackets": ciscoPingReceivedPackets,
       "ciscoPingMinRtt": ciscoPingMinRtt,
       "ciscoPingAvgRtt": ciscoPingAvgRtt,
       "ciscoPingMaxRtt": ciscoPingMaxRtt,
       "ciscoPingCompleted": ciscoPingCompleted,
       "ciscoPingEntryOwner": ciscoPingEntryOwner,
       "ciscoPingEntryStatus": ciscoPingEntryStatus,
       "ciscoPingVrfName": ciscoPingVrfName,
       "ciscoPingMIBTrapPrefix": ciscoPingMIBTrapPrefix,
       "ciscoPingMIBTraps": ciscoPingMIBTraps,
       "ciscoPingCompletion": ciscoPingCompletion,
       "ciscoPingMIBConformance": ciscoPingMIBConformance,
       "ciscoPingMIBCompliances": ciscoPingMIBCompliances,
       "ciscoPingMIBCompliance": ciscoPingMIBCompliance,
       "ciscoPingMIBComplianceVpn": ciscoPingMIBComplianceVpn,
       "ciscoPingMIBGroups": ciscoPingMIBGroups,
       "ciscoPingMIBGroup": ciscoPingMIBGroup,
       "ciscoPingMIBGroupVpn": ciscoPingMIBGroupVpn,
       "ciscoPingMIBNotificationGroup": ciscoPingMIBNotificationGroup}
)
