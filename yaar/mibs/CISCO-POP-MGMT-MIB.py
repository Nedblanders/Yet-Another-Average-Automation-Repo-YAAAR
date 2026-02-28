# SNMP MIB module (CISCO-POP-MGMT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-POP-MGMT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:49 2026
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

(dsx1LineIndex,
 dsx1LineStatus) = mibBuilder.importSymbols(
    "DS1-MIB",
    "dsx1LineIndex",
    "dsx1LineStatus")

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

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
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoPopMgmtMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19)
)
if mibBuilder.loadTexts:
    ciscoPopMgmtMIB.setRevisions(
        ("2005-12-21 00:00",
         "2002-12-26 00:00",
         "2000-11-29 00:00",
         "2000-03-03 00:00",
         "1998-02-02 00:00",
         "1997-10-21 00:00",
         "1997-05-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPopMgmtMIB.setLastUpdated("200512210000Z")
if mibBuilder.loadTexts:
    ciscoPopMgmtMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPopMgmtMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-apm@cisco.com")
if mibBuilder.loadTexts:
    ciscoPopMgmtMIB.setDescription("Cisco Point Of Presence Management MIB to provide DSX1 and DSX0 facilities management and call summaries.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoPopMgmtMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPopMgmtMIBObjects = _CiscoPopMgmtMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1)
)
_CpmDS0Usage_ObjectIdentity = ObjectIdentity
cpmDS0Usage = _CpmDS0Usage_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1)
)
_CpmDS0UsageTable_Object = MibTable
cpmDS0UsageTable = _CpmDS0UsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cpmDS0UsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0UsageTable.setDescription("The DS0 usage table is for hardware and software objects not used as interfaces, and not covered in rfc1213. These objects include analog calls coming over ISDN, Channelized T1, and Channelized E1. This table is created for every DS1 line in the device.")
_CpmDS0UsageEntry_Object = MibTableRow
cpmDS0UsageEntry = _CpmDS0UsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1)
)
cpmDS0UsageEntry.setIndexNames(
    (0, "CISCO-POP-MGMT-MIB", "cpmDS1SlotIndex"),
    (0, "CISCO-POP-MGMT-MIB", "cpmDS1PortIndex"),
    (0, "CISCO-POP-MGMT-MIB", "cpmChannelIndex"),
)
if mibBuilder.loadTexts:
    cpmDS0UsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0UsageEntry.setDescription("An entry in the DS0 Usage table.")


class _CpmDS1SlotIndex_Type(Integer32):
    """Custom type cpmDS1SlotIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmDS1SlotIndex_Type.__name__ = "Integer32"
_CpmDS1SlotIndex_Object = MibTableColumn
cpmDS1SlotIndex = _CpmDS1SlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 1),
    _CpmDS1SlotIndex_Type()
)
cpmDS1SlotIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmDS1SlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1SlotIndex.setDescription("The slot index indicates the slot number on the device where the DS1 card resides.")


class _CpmDS1PortIndex_Type(Integer32):
    """Custom type cpmDS1PortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmDS1PortIndex_Type.__name__ = "Integer32"
_CpmDS1PortIndex_Object = MibTableColumn
cpmDS1PortIndex = _CpmDS1PortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 2),
    _CpmDS1PortIndex_Type()
)
cpmDS1PortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmDS1PortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1PortIndex.setDescription("The port index indicates the port number of a specific DS1 on the DS1 card in the slot")


class _CpmChannelIndex_Type(Integer32):
    """Custom type cpmChannelIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmChannelIndex_Type.__name__ = "Integer32"
_CpmChannelIndex_Object = MibTableColumn
cpmChannelIndex = _CpmChannelIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 3),
    _CpmChannelIndex_Type()
)
cpmChannelIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmChannelIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmChannelIndex.setDescription("The channel index that distinguishes the DS0 timeslot of the DS1 port. The range of the channel index is based on the number of T1/E1 channels: 1-24(T1) and 1-31(E1).")


class _CpmConfiguredType_Type(Integer32):
    """Custom type cpmConfiguredType based on Integer32"""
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
        *(("unknown", 1),
          ("isdn", 2),
          ("ct1", 3),
          ("ce1", 4))
    )


_CpmConfiguredType_Type.__name__ = "Integer32"
_CpmConfiguredType_Object = MibTableColumn
cpmConfiguredType = _CpmConfiguredType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 4),
    _CpmConfiguredType_Type()
)
cpmConfiguredType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmConfiguredType.setStatus("current")
if mibBuilder.loadTexts:
    cpmConfiguredType.setDescription("The configured technology for the channel: ISDN(2), Channelized T1 (3) or Channelized E1 (4).")


class _CpmDS0CallType_Type(Integer32):
    """Custom type cpmDS0CallType based on Integer32"""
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
        *(("idle", 1),
          ("unknown", 2),
          ("analog", 3),
          ("digital", 4),
          ("v110", 5),
          ("v120", 6),
          ("voice", 7))
    )


_CpmDS0CallType_Type.__name__ = "Integer32"
_CpmDS0CallType_Object = MibTableColumn
cpmDS0CallType = _CpmDS0CallType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 5),
    _CpmDS0CallType_Type()
)
cpmDS0CallType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS0CallType.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0CallType.setDescription("The type of the current call carried by this DS0. idle - This DS0 is currently idle. unknown - The data type of the call currently occupying this DS0 is not one of the types listed here. analog - The data type of the call currently occupying this DS0 is analog, i.e. a modem call. digital - The data type of the call currently occupying this DS0 is digital. v110 - The call currently occupying this DS0 is a V110 call. v120 - The call currently occupying this DS0 is a V120 call. voice - The call currently occupying this DS0 is a voice call.")


class _CpmL2Encapsulation_Type(Integer32):
    """Custom type cpmL2Encapsulation based on Integer32"""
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
              8)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("unknown", 2),
          ("ppp", 3),
          ("slip", 4),
          ("arap", 5),
          ("hdlc", 6),
          ("exec", 7),
          ("voice", 8))
    )


_CpmL2Encapsulation_Type.__name__ = "Integer32"
_CpmL2Encapsulation_Object = MibTableColumn
cpmL2Encapsulation = _CpmL2Encapsulation_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 6),
    _CpmL2Encapsulation_Type()
)
cpmL2Encapsulation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmL2Encapsulation.setStatus("current")
if mibBuilder.loadTexts:
    cpmL2Encapsulation.setDescription("The data link encapsulation of the call currently occuppying this DS0: idle - This DS0 is currently idle. unknown - The encapsulation of the currently active call on this DS0 is not one of the options following. PPP - slip - arap - hdlc - exec - voice - voice encapsulation; IANA type voiceEncap(103)")
_CpmCallCount_Type = Counter32
_CpmCallCount_Object = MibTableColumn
cpmCallCount = _CpmCallCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 7),
    _CpmCallCount_Type()
)
cpmCallCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCallCount.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallCount.setDescription("The number of calls that have occupied this DS0.")
_CpmTimeInUse_Type = TimeTicks
_CpmTimeInUse_Object = MibTableColumn
cpmTimeInUse = _CpmTimeInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 8),
    _CpmTimeInUse_Type()
)
cpmTimeInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmTimeInUse.setStatus("current")
if mibBuilder.loadTexts:
    cpmTimeInUse.setDescription("The amount of time that this DS0 has been in use. This is computed by summing up the call durations of all past calls that have occupied this DS0.")
_CpmInOctets_Type = Counter32
_CpmInOctets_Object = MibTableColumn
cpmInOctets = _CpmInOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 9),
    _CpmInOctets_Type()
)
cpmInOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmInOctets.setStatus("current")
if mibBuilder.loadTexts:
    cpmInOctets.setDescription("The total number of octets received on this DS0 for data calls (cpmDS0CallType has the value 'analog(3)' or 'digital(4)' or 'v110(5)' or 'v120(6)'). All the received 'raw' octets are counted, including any protocol headers which may or may not be present, depending on the service type of data call.")
_CpmOutOctets_Type = Counter32
_CpmOutOctets_Object = MibTableColumn
cpmOutOctets = _CpmOutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 10),
    _CpmOutOctets_Type()
)
cpmOutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmOutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cpmOutOctets.setDescription("The total number of octets transmitted on this DS0 for data calls (cpmDS0CallType has the value 'analog(3)' or 'digital(4)' or 'v110(5)' or 'v120(6)'). All the transmitted 'raw' octets are counted, including any protocol headers which may or may not be present, depending on the service type of data call.")
_CpmInPackets_Type = Counter32
_CpmInPackets_Object = MibTableColumn
cpmInPackets = _CpmInPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 11),
    _CpmInPackets_Type()
)
cpmInPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmInPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpmInPackets.setDescription("The total number of packets received on this DS0 for data calls (cpmDS0CallTyp has the value 'analog(3)' or 'digital(4)' or 'v110(5)' or 'v120(6)').")
_CpmOutPackets_Type = Counter32
_CpmOutPackets_Object = MibTableColumn
cpmOutPackets = _CpmOutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 12),
    _CpmOutPackets_Type()
)
cpmOutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmOutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpmOutPackets.setDescription("The total number of packets transmitted on this DS0 for data calls (cpmDS0CallTyp has the value 'analog(3)' or 'digital(4)' or 'v110(5)' or 'v120(6)').")
_CpmAssociatedInterface_Type = InterfaceIndexOrZero
_CpmAssociatedInterface_Object = MibTableColumn
cpmAssociatedInterface = _CpmAssociatedInterface_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 1, 1, 13),
    _CpmAssociatedInterface_Type()
)
cpmAssociatedInterface.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmAssociatedInterface.setStatus("current")
if mibBuilder.loadTexts:
    cpmAssociatedInterface.setDescription("This is the value of ifIndex when the specific channel has an active call with a corresponding interface in the ifTable. For example, a digital ISDN call has a value pointing to the B-Channel entry in the ifTable. A modem call over ISDN or CT1/CE1 has a value pointing to the async interface of the modem assigned to this call. If the channel is idle, this value is 0.")
_CpmISDNCfgBChanInUseForAnalog_Type = Gauge32
_CpmISDNCfgBChanInUseForAnalog_Object = MibScalar
cpmISDNCfgBChanInUseForAnalog = _CpmISDNCfgBChanInUseForAnalog_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 2),
    _CpmISDNCfgBChanInUseForAnalog_Type()
)
cpmISDNCfgBChanInUseForAnalog.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCfgBChanInUseForAnalog.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCfgBChanInUseForAnalog.setDescription("The number of configured ISDN B-Channels that are currently occupied by analog calls.")
_CpmISDNCfgBChannelsInUse_Type = Gauge32
_CpmISDNCfgBChannelsInUse_Object = MibScalar
cpmISDNCfgBChannelsInUse = _CpmISDNCfgBChannelsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 3),
    _CpmISDNCfgBChannelsInUse_Type()
)
cpmISDNCfgBChannelsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelsInUse.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelsInUse.setDescription("The number of configured ISDN B-Channels that are currently occupied by both Digital and Analog calls.")
_CpmActiveDS0s_Type = Gauge32
_CpmActiveDS0s_Object = MibScalar
cpmActiveDS0s = _CpmActiveDS0s_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 4),
    _CpmActiveDS0s_Type()
)
cpmActiveDS0s.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveDS0s.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveDS0s.setDescription("The number of DS0s that are currently in use.")
_CpmPPPCalls_Type = Gauge32
_CpmPPPCalls_Object = MibScalar
cpmPPPCalls = _CpmPPPCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 5),
    _CpmPPPCalls_Type()
)
cpmPPPCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmPPPCalls.setStatus("current")
if mibBuilder.loadTexts:
    cpmPPPCalls.setDescription("The current number of active PPP calls received by the managed device")
_CpmV120Calls_Type = Gauge32
_CpmV120Calls_Object = MibScalar
cpmV120Calls = _CpmV120Calls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 6),
    _CpmV120Calls_Type()
)
cpmV120Calls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmV120Calls.setStatus("current")
if mibBuilder.loadTexts:
    cpmV120Calls.setDescription("The current number of active V.120 calls received by the managed device")
_CpmV110Calls_Type = Gauge32
_CpmV110Calls_Object = MibScalar
cpmV110Calls = _CpmV110Calls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 7),
    _CpmV110Calls_Type()
)
cpmV110Calls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmV110Calls.setStatus("current")
if mibBuilder.loadTexts:
    cpmV110Calls.setDescription("The current number of active V.110 calls received by the managed device")
_CpmActiveDS0sHighWaterMark_Type = Counter32
_CpmActiveDS0sHighWaterMark_Object = MibScalar
cpmActiveDS0sHighWaterMark = _CpmActiveDS0sHighWaterMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 8),
    _CpmActiveDS0sHighWaterMark_Type()
)
cpmActiveDS0sHighWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveDS0sHighWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveDS0sHighWaterMark.setDescription("The high water mark for number of DS0s that are active simultaneously")
_CpmDS1DS0UsageTable_Object = MibTable
cpmDS1DS0UsageTable = _CpmDS1DS0UsageTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9)
)
if mibBuilder.loadTexts:
    cpmDS1DS0UsageTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1DS0UsageTable.setDescription("The DS1-DS0-usage table is for hardware and software objects not used as interfaces, and not covered in rfc1213. These objects provide information on timeslots usage for a particular DS1.")
_CpmDS1DS0UsageEntry_Object = MibTableRow
cpmDS1DS0UsageEntry = _CpmDS1DS0UsageEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1)
)
cpmDS1DS0UsageEntry.setIndexNames(
    (0, "CISCO-POP-MGMT-MIB", "cpmDS1UsageSlotIndex"),
    (0, "CISCO-POP-MGMT-MIB", "cpmDS1UsagePortIndex"),
)
if mibBuilder.loadTexts:
    cpmDS1DS0UsageEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1DS0UsageEntry.setDescription("An entry in the DS0 Usage table.")


class _CpmDS1UsageSlotIndex_Type(Integer32):
    """Custom type cpmDS1UsageSlotIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmDS1UsageSlotIndex_Type.__name__ = "Integer32"
_CpmDS1UsageSlotIndex_Object = MibTableColumn
cpmDS1UsageSlotIndex = _CpmDS1UsageSlotIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 1),
    _CpmDS1UsageSlotIndex_Type()
)
cpmDS1UsageSlotIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmDS1UsageSlotIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1UsageSlotIndex.setDescription("The slot index indicates the slot number on the device where the DS1 card resides. The slot index of the first slot is starting from 0 and increment by 1 for the next slot in the device.")


class _CpmDS1UsagePortIndex_Type(Integer32):
    """Custom type cpmDS1UsagePortIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmDS1UsagePortIndex_Type.__name__ = "Integer32"
_CpmDS1UsagePortIndex_Object = MibTableColumn
cpmDS1UsagePortIndex = _CpmDS1UsagePortIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 2),
    _CpmDS1UsagePortIndex_Type()
)
cpmDS1UsagePortIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmDS1UsagePortIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1UsagePortIndex.setDescription("The port index indicates the port number of a specific DS1 on the DS1 card in the slot. The port index of the first port is starting from 0 and increment by 1 for the next port on the DS1 card.")
_CpmDS1ActiveDS0s_Type = Gauge32
_CpmDS1ActiveDS0s_Object = MibTableColumn
cpmDS1ActiveDS0s = _CpmDS1ActiveDS0s_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 3),
    _CpmDS1ActiveDS0s_Type()
)
cpmDS1ActiveDS0s.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1ActiveDS0s.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1ActiveDS0s.setDescription("The number of DS0s that are currently in use for a particular DS1.")
_CpmDS1ActiveDS0sHighWaterMark_Type = Counter32
_CpmDS1ActiveDS0sHighWaterMark_Object = MibTableColumn
cpmDS1ActiveDS0sHighWaterMark = _CpmDS1ActiveDS0sHighWaterMark_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 4),
    _CpmDS1ActiveDS0sHighWaterMark_Type()
)
cpmDS1ActiveDS0sHighWaterMark.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1ActiveDS0sHighWaterMark.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1ActiveDS0sHighWaterMark.setDescription("The highest number of simultaneously actived DS0s on a specified DS1.")
_CpmDS1TotalAnalogCalls_Type = Counter32
_CpmDS1TotalAnalogCalls_Object = MibTableColumn
cpmDS1TotalAnalogCalls = _CpmDS1TotalAnalogCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 5),
    _CpmDS1TotalAnalogCalls_Type()
)
cpmDS1TotalAnalogCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1TotalAnalogCalls.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1TotalAnalogCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cpmDS1TotalAnalogCalls.setDescription("The accumulated number of analog data calls (cpmDS0CallType has the value 'analog(3)') on all ds0s within this DS1 since system startup. The object includes active and terminated calls.")
_CpmDS1TotalDigitalCalls_Type = Counter32
_CpmDS1TotalDigitalCalls_Object = MibTableColumn
cpmDS1TotalDigitalCalls = _CpmDS1TotalDigitalCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 6),
    _CpmDS1TotalDigitalCalls_Type()
)
cpmDS1TotalDigitalCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1TotalDigitalCalls.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1TotalDigitalCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cpmDS1TotalDigitalCalls.setDescription("The accumulated number of digital data calls (cpmDS0CallType has the value 'digital(4)') on all ds0s within this DS1 since system startup. The object includes active and terminated calls.")
_CpmDS1TotalV110Calls_Type = Counter32
_CpmDS1TotalV110Calls_Object = MibTableColumn
cpmDS1TotalV110Calls = _CpmDS1TotalV110Calls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 7),
    _CpmDS1TotalV110Calls_Type()
)
cpmDS1TotalV110Calls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1TotalV110Calls.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1TotalV110Calls.setUnits("calls")
if mibBuilder.loadTexts:
    cpmDS1TotalV110Calls.setDescription("The accumulated number of v.110 data calls (cpmDS0CallType has the value 'v110(5)') on all ds0s within this DS1 since system startup. The object includes active and terminated calls.")
_CpmDS1TotalV120Calls_Type = Counter32
_CpmDS1TotalV120Calls_Object = MibTableColumn
cpmDS1TotalV120Calls = _CpmDS1TotalV120Calls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 8),
    _CpmDS1TotalV120Calls_Type()
)
cpmDS1TotalV120Calls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1TotalV120Calls.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1TotalV120Calls.setUnits("calls")
if mibBuilder.loadTexts:
    cpmDS1TotalV120Calls.setDescription("The accumulated number of v.120 data calls (cpmDS0CallType has the value 'v120(6)') on all ds0s within this DS1 since system startup. The object includes active and terminated calls.")
_CpmDS1TotalCalls_Type = Counter32
_CpmDS1TotalCalls_Object = MibTableColumn
cpmDS1TotalCalls = _CpmDS1TotalCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 9),
    _CpmDS1TotalCalls_Type()
)
cpmDS1TotalCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1TotalCalls.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1TotalCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cpmDS1TotalCalls.setDescription("The total number of calls on all the DS0s within this DS1 since last system re-initialization. The object includes active and terminated calls. This only includes DS0s configured as bearer channels, not those configured for signaling, such as PRI D-channel.")
_CpmDS1TotalTimeInUse_Type = Unsigned32
_CpmDS1TotalTimeInUse_Object = MibTableColumn
cpmDS1TotalTimeInUse = _CpmDS1TotalTimeInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 10),
    _CpmDS1TotalTimeInUse_Type()
)
cpmDS1TotalTimeInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1TotalTimeInUse.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1TotalTimeInUse.setUnits("seconds")
if mibBuilder.loadTexts:
    cpmDS1TotalTimeInUse.setDescription("The total call duration on all the DS0s within this DS1 since last system re-initialization. This only includes DS0s configured as bearer channels, not those configured for signaling, such as PRI D-channel.")
_CpmDS1CurrentIdle_Type = Gauge32
_CpmDS1CurrentIdle_Object = MibTableColumn
cpmDS1CurrentIdle = _CpmDS1CurrentIdle_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 11),
    _CpmDS1CurrentIdle_Type()
)
cpmDS1CurrentIdle.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1CurrentIdle.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1CurrentIdle.setDescription("The total number of DS0s currently in idle state within this DS1. This only includes DS0s configured as bearer and CAS channels, not those configured for signaling, such as PRI D-channel. See cpmDS0OperStatus in the cpmDS0StatusTable for individual DS0s.")
_CpmDS1CurrentOutOfService_Type = Gauge32
_CpmDS1CurrentOutOfService_Object = MibTableColumn
cpmDS1CurrentOutOfService = _CpmDS1CurrentOutOfService_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 12),
    _CpmDS1CurrentOutOfService_Type()
)
cpmDS1CurrentOutOfService.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1CurrentOutOfService.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1CurrentOutOfService.setDescription("The total number of DS0s in this DS1 currently placed out of service. This only includes DS0s configured as bearer and CAS channels, not those configured for signaling, such as PRI D-channel. See cpmDS0OperStatus in the cpmDS0StatusTable for individual DS0s.")
_CpmDS1CurrentBusyout_Type = Gauge32
_CpmDS1CurrentBusyout_Object = MibTableColumn
cpmDS1CurrentBusyout = _CpmDS1CurrentBusyout_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 13),
    _CpmDS1CurrentBusyout_Type()
)
cpmDS1CurrentBusyout.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1CurrentBusyout.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1CurrentBusyout.setDescription("The total number of DS0s in this DS1 which currently have been requested to be busied out, but are not yet out of service. When an active call on a busied out DS0 terminates, the DS0 will be out of service, this object will be decremented and cpmDS1TotalOutOfService will be incremented. This only includes DS0s configured as bearer channels, not those configured for signaling, such as PRI D-channel. See cpmDS0AdminStatus in the cpmDS0StatusTable for individual DS0s.")
_CpmDS1InOctets_Type = Counter32
_CpmDS1InOctets_Object = MibTableColumn
cpmDS1InOctets = _CpmDS1InOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 14),
    _CpmDS1InOctets_Type()
)
cpmDS1InOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1InOctets.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1InOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cpmDS1InOctets.setDescription("The total number of octets received over all the DS0 bearer channels within this DS1 since last system re-initialization. This value is a sum of all the cpmInOctets objects in the cpmDS0UsageTable for this DS1.")
_CpmDS1OutOctets_Type = Counter32
_CpmDS1OutOctets_Object = MibTableColumn
cpmDS1OutOctets = _CpmDS1OutOctets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 15),
    _CpmDS1OutOctets_Type()
)
cpmDS1OutOctets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1OutOctets.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1OutOctets.setUnits("octets")
if mibBuilder.loadTexts:
    cpmDS1OutOctets.setDescription("The total number of octets transmitted over all the DS0 bearer channels within this DS1 since last system re-initialization. This value is a sum of all the cpmOutOctets objects in the cpmDS0UsageTable for this DS1.")
_CpmDS1InPackets_Type = Counter32
_CpmDS1InPackets_Object = MibTableColumn
cpmDS1InPackets = _CpmDS1InPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 16),
    _CpmDS1InPackets_Type()
)
cpmDS1InPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1InPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1InPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cpmDS1InPackets.setDescription("The total number of data packets received over all the DS0 bearer channels within this DS1 since last system re-initialization. This value is a sum of all the cpmInPackets objects in the cpmDS0UsageTable for this DS1. It consists of PPP or PCM voice data packets.")
_CpmDS1OutPackets_Type = Counter32
_CpmDS1OutPackets_Object = MibTableColumn
cpmDS1OutPackets = _CpmDS1OutPackets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 9, 1, 17),
    _CpmDS1OutPackets_Type()
)
cpmDS1OutPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS1OutPackets.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1OutPackets.setUnits("packets")
if mibBuilder.loadTexts:
    cpmDS1OutPackets.setDescription("The total number of data packets transmitted over all the DS0 bearer channels within this DS1 since last system re-initialization. This value is a sum of all the cpmOutPackets objects in the cpmDS0UsageTable for this DS1. It consists of PPP or PCM voice data packets.")
_CpmSW56CfgBChannelsInUse_Type = Gauge32
_CpmSW56CfgBChannelsInUse_Object = MibScalar
cpmSW56CfgBChannelsInUse = _CpmSW56CfgBChannelsInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 10),
    _CpmSW56CfgBChannelsInUse_Type()
)
cpmSW56CfgBChannelsInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmSW56CfgBChannelsInUse.setStatus("current")
if mibBuilder.loadTexts:
    cpmSW56CfgBChannelsInUse.setDescription("The number of configured SW56 B-Channels that are currently occupied by Digital calls.")
_CpmISDNCfgBChanInUseForVoice_Type = Gauge32
_CpmISDNCfgBChanInUseForVoice_Object = MibScalar
cpmISDNCfgBChanInUseForVoice = _CpmISDNCfgBChanInUseForVoice_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 11),
    _CpmISDNCfgBChanInUseForVoice_Type()
)
cpmISDNCfgBChanInUseForVoice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCfgBChanInUseForVoice.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCfgBChanInUseForVoice.setDescription("The number of configured ISDN B-Channels that are currently occupied by Voice calls.")
_CpmCASCfgBChanInUseForVoice_Type = Gauge32
_CpmCASCfgBChanInUseForVoice_Object = MibScalar
cpmCASCfgBChanInUseForVoice = _CpmCASCfgBChanInUseForVoice_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 12),
    _CpmCASCfgBChanInUseForVoice_Type()
)
cpmCASCfgBChanInUseForVoice.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCASCfgBChanInUseForVoice.setStatus("current")
if mibBuilder.loadTexts:
    cpmCASCfgBChanInUseForVoice.setDescription("The number of configured CAS Channels that are currently occupied by Voice calls.")
_CpmISDNCfgActiveDChannels_Type = Gauge32
_CpmISDNCfgActiveDChannels_Object = MibScalar
cpmISDNCfgActiveDChannels = _CpmISDNCfgActiveDChannels_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 13),
    _CpmISDNCfgActiveDChannels_Type()
)
cpmISDNCfgActiveDChannels.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCfgActiveDChannels.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCfgActiveDChannels.setDescription("The number of ISDN signaling channels which are active.")
_CpmISDNCfgBChannelsTimeInUse_Type = Counter32
_CpmISDNCfgBChannelsTimeInUse_Object = MibScalar
cpmISDNCfgBChannelsTimeInUse = _CpmISDNCfgBChannelsTimeInUse_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 14),
    _CpmISDNCfgBChannelsTimeInUse_Type()
)
cpmISDNCfgBChannelsTimeInUse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelsTimeInUse.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelsTimeInUse.setUnits("seconds")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelsTimeInUse.setDescription("The total call duration on all the ISDN B-channels since last system re-initialization.")
_CpmISDNCfgBChannelsTimeInUseAnlg_Type = Counter32
_CpmISDNCfgBChannelsTimeInUseAnlg_Object = MibScalar
cpmISDNCfgBChannelsTimeInUseAnlg = _CpmISDNCfgBChannelsTimeInUseAnlg_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 15),
    _CpmISDNCfgBChannelsTimeInUseAnlg_Type()
)
cpmISDNCfgBChannelsTimeInUseAnlg.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelsTimeInUseAnlg.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelsTimeInUseAnlg.setUnits("seconds")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelsTimeInUseAnlg.setDescription("The total analog call duration on all the ISDN B-channels since last system re-initialization. Analog call type is identified in cpmDS0CallType.")
_CpmISDNCfgBChannelCalls_Type = Counter32
_CpmISDNCfgBChannelCalls_Object = MibScalar
cpmISDNCfgBChannelCalls = _CpmISDNCfgBChannelCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 16),
    _CpmISDNCfgBChannelCalls_Type()
)
cpmISDNCfgBChannelCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelCalls.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelCalls.setDescription("The total number of calls on all the ISDN B-channels since last system re-initialization.")
_CpmISDNCfgBChannelAnalogCalls_Type = Counter32
_CpmISDNCfgBChannelAnalogCalls_Object = MibScalar
cpmISDNCfgBChannelAnalogCalls = _CpmISDNCfgBChannelAnalogCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 17),
    _CpmISDNCfgBChannelAnalogCalls_Type()
)
cpmISDNCfgBChannelAnalogCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelAnalogCalls.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelAnalogCalls.setUnits("calls")
if mibBuilder.loadTexts:
    cpmISDNCfgBChannelAnalogCalls.setDescription("The total number of analog calls on all the ISDN B-channels since last system re-initialization. Analog call type is identified in cpmDS0CallType.")
_CpmTotalISDNSyncPPPCalls_Type = Counter32
_CpmTotalISDNSyncPPPCalls_Object = MibScalar
cpmTotalISDNSyncPPPCalls = _CpmTotalISDNSyncPPPCalls_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 1, 18),
    _CpmTotalISDNSyncPPPCalls_Type()
)
cpmTotalISDNSyncPPPCalls.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmTotalISDNSyncPPPCalls.setStatus("current")
if mibBuilder.loadTexts:
    cpmTotalISDNSyncPPPCalls.setDescription("The total number of ISDN-sync PPP calls received by the managed device since last system re-initialization.")
_CpmCallFailure_ObjectIdentity = ObjectIdentity
cpmCallFailure = _CpmCallFailure_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 2)
)
_CpmISDNCallsRejected_Type = Counter32
_CpmISDNCallsRejected_Object = MibScalar
cpmISDNCallsRejected = _CpmISDNCallsRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 2, 1),
    _CpmISDNCallsRejected_Type()
)
cpmISDNCallsRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCallsRejected.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCallsRejected.setDescription("The number of rejected ISDN calls in this managed device.")
_CpmModemCallsRejected_Type = Counter32
_CpmModemCallsRejected_Object = MibScalar
cpmModemCallsRejected = _CpmModemCallsRejected_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 2, 2),
    _CpmModemCallsRejected_Type()
)
cpmModemCallsRejected.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmModemCallsRejected.setStatus("current")
if mibBuilder.loadTexts:
    cpmModemCallsRejected.setDescription("The number of rejected modem calls in this managed device.")
_CpmISDNCallsClearedAbnormally_Type = Counter32
_CpmISDNCallsClearedAbnormally_Object = MibScalar
cpmISDNCallsClearedAbnormally = _CpmISDNCallsClearedAbnormally_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 2, 3),
    _CpmISDNCallsClearedAbnormally_Type()
)
cpmISDNCallsClearedAbnormally.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNCallsClearedAbnormally.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNCallsClearedAbnormally.setDescription("The number of connected ISDN calls that have been abnormally cleared, that is, they were cleared by some event other than the following: a - The transmission of a normal disconnect message by the local end. b - The reception of a normal disconnect message from the remote end.")
_CpmModemCallsClearedAbnormally_Type = Counter32
_CpmModemCallsClearedAbnormally_Object = MibScalar
cpmModemCallsClearedAbnormally = _CpmModemCallsClearedAbnormally_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 2, 4),
    _CpmModemCallsClearedAbnormally_Type()
)
cpmModemCallsClearedAbnormally.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmModemCallsClearedAbnormally.setStatus("current")
if mibBuilder.loadTexts:
    cpmModemCallsClearedAbnormally.setDescription("The number of connected modem calls that have been abnormally cleared, that is, they were not cleared with the proper modem protocol handshakes.")
_CpmISDNNoResource_Type = Counter32
_CpmISDNNoResource_Object = MibScalar
cpmISDNNoResource = _CpmISDNNoResource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 2, 5),
    _CpmISDNNoResource_Type()
)
cpmISDNNoResource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmISDNNoResource.setStatus("current")
if mibBuilder.loadTexts:
    cpmISDNNoResource.setDescription("The number of ISDN calls that have been rejected because there is no B-Channel available to handle the call.")
_CpmModemNoResource_Type = Counter32
_CpmModemNoResource_Object = MibScalar
cpmModemNoResource = _CpmModemNoResource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 2, 6),
    _CpmModemNoResource_Type()
)
cpmModemNoResource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmModemNoResource.setStatus("current")
if mibBuilder.loadTexts:
    cpmModemNoResource.setDescription("The number of modem calls that have been rejected because there is no modem available to handle the call.")
_CpmActiveCallSummary_ObjectIdentity = ObjectIdentity
cpmActiveCallSummary = _CpmActiveCallSummary_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3)
)
_CpmActiveCallSummaryTable_Object = MibTable
cpmActiveCallSummaryTable = _CpmActiveCallSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cpmActiveCallSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveCallSummaryTable.setDescription("The active call summary table is needed to track currently active calls. This table is needed because modem calls are not in CALL-HISTORY-MIB, and the DIAL-CONTROL_MIB is not yet available.")
_CpmActiveCallSummaryEntry_Object = MibTableRow
cpmActiveCallSummaryEntry = _CpmActiveCallSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1)
)
cpmActiveCallSummaryEntry.setIndexNames(
    (0, "CISCO-POP-MGMT-MIB", "cpmActiveCallStartTimeIndex"),
    (0, "CISCO-POP-MGMT-MIB", "cpmActiveCallSummaryIndex"),
)
if mibBuilder.loadTexts:
    cpmActiveCallSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveCallSummaryEntry.setDescription("An entry in the Call Summary table.")
_CpmActiveCallStartTimeIndex_Type = TimeStamp
_CpmActiveCallStartTimeIndex_Object = MibTableColumn
cpmActiveCallStartTimeIndex = _CpmActiveCallStartTimeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 1),
    _CpmActiveCallStartTimeIndex_Type()
)
cpmActiveCallStartTimeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmActiveCallStartTimeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveCallStartTimeIndex.setDescription("The start time of the current call.")


class _CpmActiveCallSummaryIndex_Type(Integer32):
    """Custom type cpmActiveCallSummaryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmActiveCallSummaryIndex_Type.__name__ = "Integer32"
_CpmActiveCallSummaryIndex_Object = MibTableColumn
cpmActiveCallSummaryIndex = _CpmActiveCallSummaryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 2),
    _CpmActiveCallSummaryIndex_Type()
)
cpmActiveCallSummaryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmActiveCallSummaryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveCallSummaryIndex.setDescription("Arbitrary small integer to distinguish calls that occured at the same time tick.")


class _CpmActiveUserID_Type(DisplayString):
    """Custom type cpmActiveUserID based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpmActiveUserID_Type.__name__ = "DisplayString"
_CpmActiveUserID_Object = MibTableColumn
cpmActiveUserID = _CpmActiveUserID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 3),
    _CpmActiveUserID_Type()
)
cpmActiveUserID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveUserID.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveUserID.setDescription("The User login ID or zero length string if unavailable.")
_CpmActiveUserIpAddr_Type = IpAddress
_CpmActiveUserIpAddr_Object = MibTableColumn
cpmActiveUserIpAddr = _CpmActiveUserIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 4),
    _CpmActiveUserIpAddr_Type()
)
cpmActiveUserIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveUserIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveUserIpAddr.setDescription("The IP address of the call or 0.0.0.0 if unavailable. This object comes directly from IOS.")


class _CpmActiveCallType_Type(Integer32):
    """Custom type cpmActiveCallType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("analog", 2),
          ("digital", 3),
          ("v110", 4),
          ("v120", 5),
          ("voice", 6))
    )


_CpmActiveCallType_Type.__name__ = "Integer32"
_CpmActiveCallType_Object = MibTableColumn
cpmActiveCallType = _CpmActiveCallType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 5),
    _CpmActiveCallType_Type()
)
cpmActiveCallType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveCallType.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveCallType.setDescription("The call type: unknown - None of the following analog - Modem call digital - Digital call v110 - V110 Call v120 - V120 Call voice - Voice Call")


class _CpmActiveModemSlot_Type(Integer32):
    """Custom type cpmActiveModemSlot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmActiveModemSlot_Type.__name__ = "Integer32"
_CpmActiveModemSlot_Object = MibTableColumn
cpmActiveModemSlot = _CpmActiveModemSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 6),
    _CpmActiveModemSlot_Type()
)
cpmActiveModemSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveModemSlot.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveModemSlot.setDescription("Identification of modem resource allocated to call. This is the value of cmSlotIndex from CISCO-MODEM-MGMT-MIB. This value along with cpmActiveModemPort uniquely identifies a modem. Value is -1 if call does not utilize a modem.")


class _CpmActiveModemPort_Type(Integer32):
    """Custom type cpmActiveModemPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmActiveModemPort_Type.__name__ = "Integer32"
_CpmActiveModemPort_Object = MibTableColumn
cpmActiveModemPort = _CpmActiveModemPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 7),
    _CpmActiveModemPort_Type()
)
cpmActiveModemPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveModemPort.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveModemPort.setDescription("Identification of modem resource allocated to call. This is the value of cmPortIndex from CISCO-MODEM-MGMT-MIB. This value along with cpmActiveModemSlot uniquely identifies a modem. Value is -1 if call does not utilize a modem.")
_CpmActiveCallDuration_Type = TimeTicks
_CpmActiveCallDuration_Object = MibTableColumn
cpmActiveCallDuration = _CpmActiveCallDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 8),
    _CpmActiveCallDuration_Type()
)
cpmActiveCallDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveCallDuration.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveCallDuration.setDescription("The duration of the current call.")


class _CpmActiveEntrySlot_Type(Integer32):
    """Custom type cpmActiveEntrySlot based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmActiveEntrySlot_Type.__name__ = "Integer32"
_CpmActiveEntrySlot_Object = MibTableColumn
cpmActiveEntrySlot = _CpmActiveEntrySlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 9),
    _CpmActiveEntrySlot_Type()
)
cpmActiveEntrySlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveEntrySlot.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveEntrySlot.setDescription("The logical slot in which the DS1 line that the user connected on resides.")


class _CpmActiveEntryPort_Type(Integer32):
    """Custom type cpmActiveEntryPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmActiveEntryPort_Type.__name__ = "Integer32"
_CpmActiveEntryPort_Object = MibTableColumn
cpmActiveEntryPort = _CpmActiveEntryPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 10),
    _CpmActiveEntryPort_Type()
)
cpmActiveEntryPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveEntryPort.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveEntryPort.setDescription("The logical port for the DS1 line that the user connected on.")


class _CpmActiveEntryChannel_Type(Integer32):
    """Custom type cpmActiveEntryChannel based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmActiveEntryChannel_Type.__name__ = "Integer32"
_CpmActiveEntryChannel_Object = MibTableColumn
cpmActiveEntryChannel = _CpmActiveEntryChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 11),
    _CpmActiveEntryChannel_Type()
)
cpmActiveEntryChannel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveEntryChannel.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveEntryChannel.setDescription("The channel within the DS1 that is allocated to the call.")


class _CpmActiveRemotePhoneNumber_Type(DisplayString):
    """Custom type cpmActiveRemotePhoneNumber based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpmActiveRemotePhoneNumber_Type.__name__ = "DisplayString"
_CpmActiveRemotePhoneNumber_Object = MibTableColumn
cpmActiveRemotePhoneNumber = _CpmActiveRemotePhoneNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 12),
    _CpmActiveRemotePhoneNumber_Type()
)
cpmActiveRemotePhoneNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveRemotePhoneNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveRemotePhoneNumber.setDescription("The remote telephone number. For a call into the device, this is the originating number. For a call out of the device, this is the dialed number. If not available the string length is zero.")


class _CpmActiveLocalPhoneNumber_Type(DisplayString):
    """Custom type cpmActiveLocalPhoneNumber based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpmActiveLocalPhoneNumber_Type.__name__ = "DisplayString"
_CpmActiveLocalPhoneNumber_Object = MibTableColumn
cpmActiveLocalPhoneNumber = _CpmActiveLocalPhoneNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 13),
    _CpmActiveLocalPhoneNumber_Type()
)
cpmActiveLocalPhoneNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveLocalPhoneNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveLocalPhoneNumber.setDescription("The local telephone number. For a call into the device, this is the dialed number. For a call out of the device, this is the originating number. If not available the string length is zero.")
_CpmActiveTTYNumber_Type = Integer32
_CpmActiveTTYNumber_Object = MibTableColumn
cpmActiveTTYNumber = _CpmActiveTTYNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 3, 1, 1, 14),
    _CpmActiveTTYNumber_Type()
)
cpmActiveTTYNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmActiveTTYNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveTTYNumber.setDescription("The TTY number associated with this call. This information comes from the IOS 'show line' command.")
_CpmCallHistorySummary_ObjectIdentity = ObjectIdentity
cpmCallHistorySummary = _CpmCallHistorySummary_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4)
)


class _CpmCallHistorySummaryTableMaxLength_Type(Integer32):
    """Custom type cpmCallHistorySummaryTableMaxLength based on Integer32"""
    defaultValue = 100

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CpmCallHistorySummaryTableMaxLength_Type.__name__ = "Integer32"
_CpmCallHistorySummaryTableMaxLength_Object = MibScalar
cpmCallHistorySummaryTableMaxLength = _CpmCallHistorySummaryTableMaxLength_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 1),
    _CpmCallHistorySummaryTableMaxLength_Type()
)
cpmCallHistorySummaryTableMaxLength.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryTableMaxLength.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryTableMaxLength.setDescription("The upper limit on the number of entries that the cpmCallHistoryTable may contain. A value of 0 will prevent any history from being retained. When this table is full, the oldest entry will be deleted and the new one will be created.")


class _CpmCallHistorySummaryRetainTimer_Type(Integer32):
    """Custom type cpmCallHistorySummaryRetainTimer based on Integer32"""
    defaultValue = 15

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 500),
    )


_CpmCallHistorySummaryRetainTimer_Type.__name__ = "Integer32"
_CpmCallHistorySummaryRetainTimer_Object = MibScalar
cpmCallHistorySummaryRetainTimer = _CpmCallHistorySummaryRetainTimer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 2),
    _CpmCallHistorySummaryRetainTimer_Type()
)
cpmCallHistorySummaryRetainTimer.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryRetainTimer.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryRetainTimer.setUnits("minutes")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryRetainTimer.setDescription("The minimum amount of time that an cpmCallHistoryEntry will be maintained before being deleted. A value of 0 will prevent any history from being retained, but will not prevent callCompletion traps being genarated.")
_CpmCallHistorySummaryTable_Object = MibTable
cpmCallHistorySummaryTable = _CpmCallHistorySummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cpmCallHistorySummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryTable.setDescription("The call history summary table is needed to track ended active calls. This table is needed because modem calls are not in CALL-HISTORY-MIB; the CISCO-ISDN-MIB objects do not contain information about the active calls; and the DIAL-CONTROL_MIB is not yet available.")
_CpmCallHistorySummaryEntry_Object = MibTableRow
cpmCallHistorySummaryEntry = _CpmCallHistorySummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1)
)
cpmCallHistorySummaryEntry.setIndexNames(
    (0, "CISCO-POP-MGMT-MIB", "cpmCallDisconnectTimeIndex"),
    (0, "CISCO-POP-MGMT-MIB", "cpmCallStartTimeIndex"),
    (0, "CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryIndex"),
)
if mibBuilder.loadTexts:
    cpmCallHistorySummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryEntry.setDescription("An entry in the Call Summary table.")
_CpmCallDisconnectTimeIndex_Type = TimeStamp
_CpmCallDisconnectTimeIndex_Object = MibTableColumn
cpmCallDisconnectTimeIndex = _CpmCallDisconnectTimeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 1),
    _CpmCallDisconnectTimeIndex_Type()
)
cpmCallDisconnectTimeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmCallDisconnectTimeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallDisconnectTimeIndex.setDescription("The disconnect time of the call.")
_CpmCallStartTimeIndex_Type = TimeStamp
_CpmCallStartTimeIndex_Object = MibTableColumn
cpmCallStartTimeIndex = _CpmCallStartTimeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 2),
    _CpmCallStartTimeIndex_Type()
)
cpmCallStartTimeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmCallStartTimeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallStartTimeIndex.setDescription("The start time of the current call.")


class _CpmCallHistorySummaryIndex_Type(Integer32):
    """Custom type cpmCallHistorySummaryIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CpmCallHistorySummaryIndex_Type.__name__ = "Integer32"
_CpmCallHistorySummaryIndex_Object = MibTableColumn
cpmCallHistorySummaryIndex = _CpmCallHistorySummaryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 3),
    _CpmCallHistorySummaryIndex_Type()
)
cpmCallHistorySummaryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryIndex.setDescription("Arbitrary small integer to distinguish calls that occured at the same time tick.")


class _CpmUserID_Type(DisplayString):
    """Custom type cpmUserID based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpmUserID_Type.__name__ = "DisplayString"
_CpmUserID_Object = MibTableColumn
cpmUserID = _CpmUserID_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 4),
    _CpmUserID_Type()
)
cpmUserID.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmUserID.setStatus("current")
if mibBuilder.loadTexts:
    cpmUserID.setDescription("The User login ID or zero length string if unavailable. This object comes directly from IOS.")
_CpmUserIpAddr_Type = IpAddress
_CpmUserIpAddr_Object = MibTableColumn
cpmUserIpAddr = _CpmUserIpAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 5),
    _CpmUserIpAddr_Type()
)
cpmUserIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmUserIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    cpmUserIpAddr.setDescription("The IP address of the call or 0.0.0.0 if unavailable. This object comes directly from IOS.")


class _CpmCallType_Type(Integer32):
    """Custom type cpmCallType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("analog", 2),
          ("digital", 3),
          ("v110", 4),
          ("v120", 5),
          ("voice", 6))
    )


_CpmCallType_Type.__name__ = "Integer32"
_CpmCallType_Object = MibTableColumn
cpmCallType = _CpmCallType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 6),
    _CpmCallType_Type()
)
cpmCallType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCallType.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallType.setDescription("The call type: unknown - None of the following analog - Modem call digital - Digital call v110 - V110 Call v120 - V120 Call voice - Voice Call")
_CpmModemSlot_Type = Integer32
_CpmModemSlot_Object = MibTableColumn
cpmModemSlot = _CpmModemSlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 7),
    _CpmModemSlot_Type()
)
cpmModemSlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmModemSlot.setStatus("current")
if mibBuilder.loadTexts:
    cpmModemSlot.setDescription("Identification of modem resource allocated to call. This is the value of cmSlotIndex from CISCO-MODEM-MGMT-MIB. This value along with cpmModemPort uniquely identifies a modem. Value is -1 if call does not utilize a modem.")
_CpmModemPort_Type = Integer32
_CpmModemPort_Object = MibTableColumn
cpmModemPort = _CpmModemPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 8),
    _CpmModemPort_Type()
)
cpmModemPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmModemPort.setStatus("current")
if mibBuilder.loadTexts:
    cpmModemPort.setDescription("Identification of modem resource allocated to call. This is the value of cmPortIndex from CISCO-MODEM-MGMT-MIB. This value along with cpmModemSlot uniquely identifies a modem. Value is -1 if call does not utilize a modem.")
_CpmCallDuration_Type = TimeTicks
_CpmCallDuration_Object = MibTableColumn
cpmCallDuration = _CpmCallDuration_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 9),
    _CpmCallDuration_Type()
)
cpmCallDuration.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCallDuration.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallDuration.setDescription("The duration of the current call.")
_CpmEntrySlot_Type = Integer32
_CpmEntrySlot_Object = MibTableColumn
cpmEntrySlot = _CpmEntrySlot_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 10),
    _CpmEntrySlot_Type()
)
cpmEntrySlot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmEntrySlot.setStatus("current")
if mibBuilder.loadTexts:
    cpmEntrySlot.setDescription("The physical system slot in which the DS1 line that the user connected on resides.")
_CpmEntryPort_Type = Integer32
_CpmEntryPort_Object = MibTableColumn
cpmEntryPort = _CpmEntryPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 11),
    _CpmEntryPort_Type()
)
cpmEntryPort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmEntryPort.setStatus("current")
if mibBuilder.loadTexts:
    cpmEntryPort.setDescription("The logical port for the DS1 line that the user connected on.")
_CpmEntryChannel_Type = Integer32
_CpmEntryChannel_Object = MibTableColumn
cpmEntryChannel = _CpmEntryChannel_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 12),
    _CpmEntryChannel_Type()
)
cpmEntryChannel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmEntryChannel.setStatus("current")
if mibBuilder.loadTexts:
    cpmEntryChannel.setDescription("The channel within the DS1 that is allocated to the call.")


class _CpmRemotePhoneNumber_Type(DisplayString):
    """Custom type cpmRemotePhoneNumber based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpmRemotePhoneNumber_Type.__name__ = "DisplayString"
_CpmRemotePhoneNumber_Object = MibTableColumn
cpmRemotePhoneNumber = _CpmRemotePhoneNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 13),
    _CpmRemotePhoneNumber_Type()
)
cpmRemotePhoneNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmRemotePhoneNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpmRemotePhoneNumber.setDescription("The remote telephone number. For a call into the device, this is the originating number. For a call out of the device, this is the dialed number. If not available the string length is zero.")


class _CpmLocalPhoneNumber_Type(DisplayString):
    """Custom type cpmLocalPhoneNumber based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CpmLocalPhoneNumber_Type.__name__ = "DisplayString"
_CpmLocalPhoneNumber_Object = MibTableColumn
cpmLocalPhoneNumber = _CpmLocalPhoneNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 14),
    _CpmLocalPhoneNumber_Type()
)
cpmLocalPhoneNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmLocalPhoneNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpmLocalPhoneNumber.setDescription("The local telephone number. For a call into the device, this is the dialed number. For a call out of the device, this is the originating number. If not available the string length is zero.")
_CpmTTYNumber_Type = Integer32
_CpmTTYNumber_Object = MibTableColumn
cpmTTYNumber = _CpmTTYNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 4, 3, 1, 15),
    _CpmTTYNumber_Type()
)
cpmTTYNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmTTYNumber.setStatus("current")
if mibBuilder.loadTexts:
    cpmTTYNumber.setDescription("The TTY number associated with this call. This information comes from the IOS 'show line' command.")
_CpmDS0Status_ObjectIdentity = ObjectIdentity
cpmDS0Status = _CpmDS0Status_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5)
)
_CpmDS0BusyoutNotifyEnable_Type = TruthValue
_CpmDS0BusyoutNotifyEnable_Object = MibScalar
cpmDS0BusyoutNotifyEnable = _CpmDS0BusyoutNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 1),
    _CpmDS0BusyoutNotifyEnable_Type()
)
cpmDS0BusyoutNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpmDS0BusyoutNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0BusyoutNotifyEnable.setDescription("This variable controls generation of cpmDS0BusyoutNotification. When this variable is 'true(1)', generation of cpmDS0BusyoutNotification is enabled. When this variable is 'false(2)', generation of cpmDS0BusyoutNotification is disabled. The default value is 'false(2)'. ")
_CpmDS0StatusTable_Object = MibTable
cpmDS0StatusTable = _CpmDS0StatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2)
)
if mibBuilder.loadTexts:
    cpmDS0StatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0StatusTable.setDescription("The DS0 Status Table provides additional DS0 level information and configuration. This table is an extension of the cpmDS0UsageTable. ")
_CpmDS0StatusEntry_Object = MibTableRow
cpmDS0StatusEntry = _CpmDS0StatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1)
)
if mibBuilder.loadTexts:
    cpmDS0StatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0StatusEntry.setDescription("Status for an individual DS0. This entry AUGMENTS the cpmDS0UsageEntry. An entry exists for each configured DS0 in the system. ")


class _CpmDS0OperStatus_Type(Integer32):
    """Custom type cpmDS0OperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("down", 2),
          ("idle", 3),
          ("setup", 4),
          ("connected", 5),
          ("test", 6))
    )


_CpmDS0OperStatus_Type.__name__ = "Integer32"
_CpmDS0OperStatus_Object = MibTableColumn
cpmDS0OperStatus = _CpmDS0OperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1, 1),
    _CpmDS0OperStatus_Type()
)
cpmDS0OperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS0OperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0OperStatus.setDescription("The operational state of the DSO. This object provides more detailed information than the IF-MIB ifOperStatus. unknown - The DSO is in an unknown state down - The DS0 is out of service idle - This DS0 is currently idle setup - A new connection is in the process of being established connected - A active connection exists test - The DSO is undergoing internal testing ")


class _CpmDS0BusyoutAdminStatus_Type(Integer32):
    """Custom type cpmDS0BusyoutAdminStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noBusyout", 1),
          ("busyout", 2),
          ("busyoutImmediate", 3))
    )


_CpmDS0BusyoutAdminStatus_Type.__name__ = "Integer32"
_CpmDS0BusyoutAdminStatus_Object = MibTableColumn
cpmDS0BusyoutAdminStatus = _CpmDS0BusyoutAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1, 2),
    _CpmDS0BusyoutAdminStatus_Type()
)
cpmDS0BusyoutAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpmDS0BusyoutAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0BusyoutAdminStatus.setDescription("The administratively requested busyout state of the DSO. This object represents the desired busyout state of the DS0, which may or may not be reflected in the operation state, cpmDS0OperStatus. This object may be set via SNMP or the system console. noBusyout - No administrative busyout has been requested busyout - The DS0 will be shutdown when it next transitions to idle(2) cpmDS0OperStatus busyoutImmediate - Immediately transition the DS0 to down(2), terminating any current activity The effect of setting this object to busyout or busyoutImmediate is constrained by the value of cpmDS0BusyoutAllowed. If cpmDS0BusyoutAllowed has a value of false, attempting to set this object to busyout or busyoutImmediate will fail. This object provides more busyout information not available from the IF-MIB ifAdminStatus. This object reflects busyout requests configured on the local system as defined for the object cpmDS0BusyoutSource. ")
_CpmDS0BusyoutAllow_Type = TruthValue
_CpmDS0BusyoutAllow_Object = MibTableColumn
cpmDS0BusyoutAllow = _CpmDS0BusyoutAllow_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1, 3),
    _CpmDS0BusyoutAllow_Type()
)
cpmDS0BusyoutAllow.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS0BusyoutAllow.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0BusyoutAllow.setDescription("The object indicates if busyout requests for this DSO will be allowed. true - Setting cpmDS0BusyoutAdminStatus to busyout(2) or busyoutImmediate(3) will be accepted false - Busyout requests for this DS0 are not allowed The default value is true(1). If cpmDS0BusyoutAllowed has a value of false(2), attempting to set cpmDS0BusyoutAdminStatus to busyout or busyoutImmediate will fail. This object only constrains setting the value of cpmDS0BusyoutAdminStatus when cpmDS0BusyoutAdminStatus is set via SNMP. ")


class _CpmDS0BusyoutStatus_Type(Integer32):
    """Custom type cpmDS0BusyoutStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noBusyout", 1),
          ("busyoutPending", 2),
          ("busiedOut", 3))
    )


_CpmDS0BusyoutStatus_Type.__name__ = "Integer32"
_CpmDS0BusyoutStatus_Object = MibTableColumn
cpmDS0BusyoutStatus = _CpmDS0BusyoutStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1, 4),
    _CpmDS0BusyoutStatus_Type()
)
cpmDS0BusyoutStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS0BusyoutStatus.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0BusyoutStatus.setDescription("The busyout status of the DSO. noBusyout - The DS0 is not busied out nor has a busyout pending. busyoutPending - The DS0 has a busyout request pending. It will shutdown when it next transitions to idle(2) cpmDS0OperStatus. busiedOut - The DS0 is out of service due to a busyout request. This object is needed to reflect busyouts initiated other than administrativly, as described in cpmDS0BusyoutSource. ")


class _CpmDS0BusyoutSource_Type(Integer32):
    """Custom type cpmDS0BusyoutSource based on Integer32"""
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
        *(("none", 1),
          ("local", 2),
          ("internal", 3),
          ("remote", 4))
    )


_CpmDS0BusyoutSource_Type.__name__ = "Integer32"
_CpmDS0BusyoutSource_Object = MibTableColumn
cpmDS0BusyoutSource = _CpmDS0BusyoutSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1, 5),
    _CpmDS0BusyoutSource_Type()
)
cpmDS0BusyoutSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS0BusyoutSource.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0BusyoutSource.setDescription("The source of the busyout request either pending or active for the DSO. none - The DS0 is not busied out nor has a busyout request pending local - The DS0 is busied out or has a pending request due to an adminstrative command issued locally. internal - The DS0 is busied out or has a pending request due to internal system processing. remote - The DS0 is busied out or has a pending request due to a request from the peer switch. ")
_CpmDS0BusyoutTime_Type = TimeStamp
_CpmDS0BusyoutTime_Object = MibTableColumn
cpmDS0BusyoutTime = _CpmDS0BusyoutTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1, 6),
    _CpmDS0BusyoutTime_Type()
)
cpmDS0BusyoutTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS0BusyoutTime.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0BusyoutTime.setDescription("Value of sysUpTime when the most recent busyout request was issued for this DS0. The value is zero indicates no busyout request has been issued. ")


class _CpmDS0ConfigFunction_Type(Integer32):
    """Custom type cpmDS0ConfigFunction based on Integer32"""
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
          ("t1CcsSignallingChan", 2),
          ("t1CcsBearerChan", 3),
          ("e1CcsSignallingChan", 4),
          ("e1CcsBearerChan", 5),
          ("t1CasChan", 6),
          ("e1CasChan", 7))
    )


_CpmDS0ConfigFunction_Type.__name__ = "Integer32"
_CpmDS0ConfigFunction_Object = MibTableColumn
cpmDS0ConfigFunction = _CpmDS0ConfigFunction_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1, 7),
    _CpmDS0ConfigFunction_Type()
)
cpmDS0ConfigFunction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS0ConfigFunction.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0ConfigFunction.setDescription("The object indicates the function this DSO is configured to provide. This object provides more detail than cpmConfiguredType. unknown - Unknown configuration t1SignallingChan - DS0 is configured as a T1 common channel signalling (CCS) such as ISDN PRI D-channel t1CcsBearerChan - DS0 is configured as a T1 common channel signalling (CCS) bearer channel e1SignallingChan - DS0 is configured as a E1 common channel signalling (CCS) such as ISDN PRI D-channel e1CcsBearerChan - DS0 is configured as a E1 common channel signalling (CCS) bearer channel t1CasChan - DS0 is configured as a T1 channel associated signalling channel e1CasChan - DS0 is configured as a E1 channel associated signalling channel ")
_CpmDS0InterfaceIndex_Type = InterfaceIndexOrZero
_CpmDS0InterfaceIndex_Object = MibTableColumn
cpmDS0InterfaceIndex = _CpmDS0InterfaceIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 5, 2, 1, 8),
    _CpmDS0InterfaceIndex_Type()
)
cpmDS0InterfaceIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmDS0InterfaceIndex.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0InterfaceIndex.setDescription("This is the value of ifIndex in the ifTable for this DS0.")
_CpmDS1LoopbackNotifyConfig_ObjectIdentity = ObjectIdentity
cpmDS1LoopbackNotifyConfig = _CpmDS1LoopbackNotifyConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 6)
)
_CpmDS1LoopbackNotifyEnable_Type = TruthValue
_CpmDS1LoopbackNotifyEnable_Object = MibScalar
cpmDS1LoopbackNotifyEnable = _CpmDS1LoopbackNotifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 6, 1),
    _CpmDS1LoopbackNotifyEnable_Type()
)
cpmDS1LoopbackNotifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cpmDS1LoopbackNotifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1LoopbackNotifyEnable.setDescription("This variable controls the generation of cpmDS1LoopbackNotification When this variable is 'true(1)', generation of these notification is enabled. When this variable is 'false(2)', generation is disabled The default value is 'false(2)'. ")
_CpmCallVolume_ObjectIdentity = ObjectIdentity
cpmCallVolume = _CpmCallVolume_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 7)
)
_CpmCallVolSuccISDNDigital_Type = Counter32
_CpmCallVolSuccISDNDigital_Object = MibScalar
cpmCallVolSuccISDNDigital = _CpmCallVolSuccISDNDigital_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 7, 1),
    _CpmCallVolSuccISDNDigital_Type()
)
cpmCallVolSuccISDNDigital.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCallVolSuccISDNDigital.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallVolSuccISDNDigital.setDescription("The number of incoming and outgoing successful ISDN digital data calls (cpmDS0CallType has the value 'digital(4)'), since system startup. A successful call is a terminated call that has a disconnect cause of 'normal call clearing(16)'.")
_CpmCallVolAnalogCallClearedNormally_Type = Counter32
_CpmCallVolAnalogCallClearedNormally_Object = MibScalar
cpmCallVolAnalogCallClearedNormally = _CpmCallVolAnalogCallClearedNormally_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 1, 7, 2),
    _CpmCallVolAnalogCallClearedNormally_Type()
)
cpmCallVolAnalogCallClearedNormally.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpmCallVolAnalogCallClearedNormally.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallVolAnalogCallClearedNormally.setDescription("The number of incoming and outgoing successful analog data calls which use modem resource (cpmDS0CallType has the value 'analog(3)'), since system startup. A successful call is a terminated call who is cleared by the proper modem protocol handshake.")
_CPopMgmtMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cPopMgmtMIBNotificationPrefix = _CPopMgmtMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 2)
)
_CpmNotifications_ObjectIdentity = ObjectIdentity
cpmNotifications = _CpmNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 2, 0)
)
_CpmMIBConformance_ObjectIdentity = ObjectIdentity
cpmMIBConformance = _CpmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3)
)
_CpmMIBCompliances_ObjectIdentity = ObjectIdentity
cpmMIBCompliances = _CpmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 1)
)
_CpmMIBGroups_ObjectIdentity = ObjectIdentity
cpmMIBGroups = _CpmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2)
)
cpmDS0UsageEntry.registerAugmentions(
    ("CISCO-POP-MGMT-MIB",
     "cpmDS0StatusEntry")
)
cpmDS0StatusEntry.setIndexNames(*cpmDS0UsageEntry.getIndexNames())

# Managed Objects groups

cpmDS0UsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 1)
)
cpmDS0UsageGroup.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmConfiguredType"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0CallType"),
        ("CISCO-POP-MGMT-MIB", "cpmL2Encapsulation"),
        ("CISCO-POP-MGMT-MIB", "cpmCallCount"),
        ("CISCO-POP-MGMT-MIB", "cpmTimeInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmInOctets"),
        ("CISCO-POP-MGMT-MIB", "cpmOutOctets"),
        ("CISCO-POP-MGMT-MIB", "cpmInPackets"),
        ("CISCO-POP-MGMT-MIB", "cpmOutPackets"),
        ("CISCO-POP-MGMT-MIB", "cpmAssociatedInterface"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChanInUseForAnalog"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChannelsInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveDS0s"),
        ("CISCO-POP-MGMT-MIB", "cpmPPPCalls"),
        ("CISCO-POP-MGMT-MIB", "cpmV120Calls"),
        ("CISCO-POP-MGMT-MIB", "cpmV110Calls"))
)
if mibBuilder.loadTexts:
    cpmDS0UsageGroup.setStatus("obsolete")
if mibBuilder.loadTexts:
    cpmDS0UsageGroup.setDescription("A collection of objects providing the analog and digital statistics for a DS1.")

cpmCallFailureGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 2)
)
cpmCallFailureGroup.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmISDNCallsRejected"),
        ("CISCO-POP-MGMT-MIB", "cpmModemCallsRejected"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCallsClearedAbnormally"),
        ("CISCO-POP-MGMT-MIB", "cpmModemCallsClearedAbnormally"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNNoResource"),
        ("CISCO-POP-MGMT-MIB", "cpmModemNoResource"))
)
if mibBuilder.loadTexts:
    cpmCallFailureGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallFailureGroup.setDescription("A collection of objects providing aggregate totals of call failures")

cpmActiveCallSummaryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 3)
)
cpmActiveCallSummaryGroup.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmActiveUserID"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveCallType"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveUserIpAddr"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveModemSlot"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveModemPort"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveCallDuration"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveEntrySlot"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveEntryPort"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveEntryChannel"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveRemotePhoneNumber"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveLocalPhoneNumber"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveTTYNumber"))
)
if mibBuilder.loadTexts:
    cpmActiveCallSummaryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmActiveCallSummaryGroup.setDescription("A collection of objects providing the summary of the currently active calls.")

cpmCallHistorySummaryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 4)
)
cpmCallHistorySummaryGroup.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryTableMaxLength"),
        ("CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryRetainTimer"),
        ("CISCO-POP-MGMT-MIB", "cpmUserID"),
        ("CISCO-POP-MGMT-MIB", "cpmUserIpAddr"),
        ("CISCO-POP-MGMT-MIB", "cpmCallType"),
        ("CISCO-POP-MGMT-MIB", "cpmModemSlot"),
        ("CISCO-POP-MGMT-MIB", "cpmModemPort"),
        ("CISCO-POP-MGMT-MIB", "cpmCallDuration"),
        ("CISCO-POP-MGMT-MIB", "cpmEntrySlot"),
        ("CISCO-POP-MGMT-MIB", "cpmEntryPort"),
        ("CISCO-POP-MGMT-MIB", "cpmEntryChannel"),
        ("CISCO-POP-MGMT-MIB", "cpmRemotePhoneNumber"),
        ("CISCO-POP-MGMT-MIB", "cpmLocalPhoneNumber"),
        ("CISCO-POP-MGMT-MIB", "cpmTTYNumber"))
)
if mibBuilder.loadTexts:
    cpmCallHistorySummaryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallHistorySummaryGroup.setDescription("A collection of objects providing the summary of calls that were recently terminated.")

cpmDS0UsageGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 5)
)
cpmDS0UsageGroupRev1.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmConfiguredType"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0CallType"),
        ("CISCO-POP-MGMT-MIB", "cpmL2Encapsulation"),
        ("CISCO-POP-MGMT-MIB", "cpmCallCount"),
        ("CISCO-POP-MGMT-MIB", "cpmTimeInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmInOctets"),
        ("CISCO-POP-MGMT-MIB", "cpmOutOctets"),
        ("CISCO-POP-MGMT-MIB", "cpmInPackets"),
        ("CISCO-POP-MGMT-MIB", "cpmOutPackets"),
        ("CISCO-POP-MGMT-MIB", "cpmAssociatedInterface"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChanInUseForAnalog"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChannelsInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveDS0s"),
        ("CISCO-POP-MGMT-MIB", "cpmPPPCalls"),
        ("CISCO-POP-MGMT-MIB", "cpmV120Calls"),
        ("CISCO-POP-MGMT-MIB", "cpmV110Calls"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveDS0sHighWaterMark"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1ActiveDS0s"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1ActiveDS0sHighWaterMark"),
        ("CISCO-POP-MGMT-MIB", "cpmSW56CfgBChannelsInUse"))
)
if mibBuilder.loadTexts:
    cpmDS0UsageGroupRev1.setStatus("obsolete")
if mibBuilder.loadTexts:
    cpmDS0UsageGroupRev1.setDescription("A collection of objects providing the analog and digital statistics for a DS1.")

cpmDS0UsageGroupRev2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 6)
)
cpmDS0UsageGroupRev2.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmConfiguredType"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0CallType"),
        ("CISCO-POP-MGMT-MIB", "cpmL2Encapsulation"),
        ("CISCO-POP-MGMT-MIB", "cpmCallCount"),
        ("CISCO-POP-MGMT-MIB", "cpmTimeInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmInOctets"),
        ("CISCO-POP-MGMT-MIB", "cpmOutOctets"),
        ("CISCO-POP-MGMT-MIB", "cpmInPackets"),
        ("CISCO-POP-MGMT-MIB", "cpmOutPackets"),
        ("CISCO-POP-MGMT-MIB", "cpmAssociatedInterface"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChanInUseForAnalog"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChannelsInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveDS0s"),
        ("CISCO-POP-MGMT-MIB", "cpmPPPCalls"),
        ("CISCO-POP-MGMT-MIB", "cpmV120Calls"),
        ("CISCO-POP-MGMT-MIB", "cpmV110Calls"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveDS0sHighWaterMark"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1ActiveDS0s"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1ActiveDS0sHighWaterMark"),
        ("CISCO-POP-MGMT-MIB", "cpmSW56CfgBChannelsInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChanInUseForVoice"),
        ("CISCO-POP-MGMT-MIB", "cpmCASCfgBChanInUseForVoice"))
)
if mibBuilder.loadTexts:
    cpmDS0UsageGroupRev2.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0UsageGroupRev2.setDescription("A collection of objects providing the analog and digital statistics for a DS1.")

cpmDS1UsageGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 7)
)
cpmDS1UsageGroup.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS1TotalAnalogCalls"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1TotalDigitalCalls"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1TotalV110Calls"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1TotalV120Calls"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1TotalCalls"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1TotalTimeInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1CurrentIdle"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1CurrentOutOfService"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1CurrentBusyout"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1InOctets"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1OutOctets"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1InPackets"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1OutPackets"))
)
if mibBuilder.loadTexts:
    cpmDS1UsageGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1UsageGroup.setDescription("A collection of objects providing statistics aggregation across DS0s within a DS1.")

cpmSystemGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 8)
)
cpmSystemGroup.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmISDNCfgActiveDChannels"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChannelsTimeInUse"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChannelsTimeInUseAnlg"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChannelCalls"),
        ("CISCO-POP-MGMT-MIB", "cpmISDNCfgBChannelAnalogCalls"),
        ("CISCO-POP-MGMT-MIB", "cpmTotalISDNSyncPPPCalls"))
)
if mibBuilder.loadTexts:
    cpmSystemGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmSystemGroup.setDescription("A collection of objects providing statistics aggregation for the entire system.")

cpmDS0StatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 9)
)
cpmDS0StatusGroup.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutNotifyEnable"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0OperStatus"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutAdminStatus"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutAllow"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutStatus"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutSource"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutTime"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0ConfigFunction"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0InterfaceIndex"))
)
if mibBuilder.loadTexts:
    cpmDS0StatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS0StatusGroup.setDescription("A collection of objects providing the status for a DS0.")

cpmDS1LoopbackNotifyConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 11)
)
cpmDS1LoopbackNotifyConfigGroup.setObjects(
    ("CISCO-POP-MGMT-MIB", "cpmDS1LoopbackNotifyEnable")
)
if mibBuilder.loadTexts:
    cpmDS1LoopbackNotifyConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmDS1LoopbackNotifyConfigGroup.setDescription("A collection of objects providing the notification configuration ")

cpmCallVolumeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 12)
)
cpmCallVolumeGroup.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmCallVolSuccISDNDigital"),
        ("CISCO-POP-MGMT-MIB", "cpmCallVolAnalogCallClearedNormally"))
)
if mibBuilder.loadTexts:
    cpmCallVolumeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpmCallVolumeGroup.setDescription("A collection of objects providing aggregate totals of call successfully completed")


# Notification objects

cpmDS0BusyoutNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 2, 0, 1)
)
cpmDS0BusyoutNotification.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutStatus"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutTime"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutSource"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0InterfaceIndex"))
)
if mibBuilder.loadTexts:
    cpmDS0BusyoutNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpmDS0BusyoutNotification.setDescription("This notification is sent when there is a state change in cpmDS0BusyoutStatus object.")

cpmDS1LoopbackNotification = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 2, 0, 2)
)
cpmDS1LoopbackNotification.setObjects(
      *(("DS1-MIB", "dsx1LineStatus"),
        ("DS1-MIB", "dsx1LineIndex"))
)
if mibBuilder.loadTexts:
    cpmDS1LoopbackNotification.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpmDS1LoopbackNotification.setDescription("This notification is sent when there is a state change in dsx1LineStatus object of RFC1406-MIB.")


# Notifications groups

cpmNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 10)
)
cpmNotificationGroup.setObjects(
    ("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutNotification")
)
if mibBuilder.loadTexts:
    cpmNotificationGroup.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpmNotificationGroup.setDescription("The collection of notifications ")

cpmNotificationGroupRev1 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 2, 13)
)
cpmNotificationGroupRev1.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0BusyoutNotification"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1LoopbackNotification"))
)
if mibBuilder.loadTexts:
    cpmNotificationGroupRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpmNotificationGroupRev1.setDescription("The collection of notifications ")


# Agent capabilities


# Module compliance

cpmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 1, 1)
)
cpmMIBCompliance.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0UsageGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallFailureGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveCallSummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryGroup"))
)
if mibBuilder.loadTexts:
    cpmMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cpmMIBCompliance.setDescription("The compliance statement used in a PoPM Stack, which implement the Cisco PoP Management MIB")

cpmMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 1, 2)
)
cpmMIBComplianceRev1.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0UsageGroupRev1"),
        ("CISCO-POP-MGMT-MIB", "cpmCallFailureGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveCallSummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryGroup"))
)
if mibBuilder.loadTexts:
    cpmMIBComplianceRev1.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cpmMIBComplianceRev1.setDescription("The compliance statement used in a PoPM Stack, which implement the Cisco PoP Management MIB")

cpmComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 1, 3)
)
cpmComplianceRev2.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0UsageGroupRev2"),
        ("CISCO-POP-MGMT-MIB", "cpmCallFailureGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveCallSummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryGroup"))
)
if mibBuilder.loadTexts:
    cpmComplianceRev2.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cpmComplianceRev2.setDescription("The compliance statement used in a PoPM Stack, which implement the Cisco PoP Management MIB")

cpmMIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 1, 4)
)
cpmMIBComplianceRev3.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0UsageGroupRev2"),
        ("CISCO-POP-MGMT-MIB", "cpmCallFailureGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveCallSummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0StatusGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1UsageGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmSystemGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmNotificationGroup"))
)
if mibBuilder.loadTexts:
    cpmMIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpmMIBComplianceRev3.setDescription("The compliance statement used in a PoPM Stack, which implement the Cisco PoP Management MIB")

cpmMIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 1, 5)
)
cpmMIBComplianceRev4.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0UsageGroupRev2"),
        ("CISCO-POP-MGMT-MIB", "cpmCallFailureGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveCallSummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallVolumeGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0StatusGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1UsageGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmSystemGroup"))
)
if mibBuilder.loadTexts:
    cpmMIBComplianceRev4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cpmMIBComplianceRev4.setDescription("The compliance statement used in a PoPM Stack, which implement the Cisco PoP Management MIB")

cpmMIBComplianceRev5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 19, 3, 1, 6)
)
cpmMIBComplianceRev5.setObjects(
      *(("CISCO-POP-MGMT-MIB", "cpmDS0UsageGroupRev2"),
        ("CISCO-POP-MGMT-MIB", "cpmCallFailureGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmActiveCallSummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallHistorySummaryGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmCallVolumeGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmDS0StatusGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1UsageGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmSystemGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmDS1LoopbackNotifyConfigGroup"),
        ("CISCO-POP-MGMT-MIB", "cpmNotificationGroupRev1"))
)
if mibBuilder.loadTexts:
    cpmMIBComplianceRev5.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpmMIBComplianceRev5.setDescription("The compliance statement used in a PoPM Stack, which implement the Cisco PoP Management MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-POP-MGMT-MIB",
    **{"ciscoPopMgmtMIB": ciscoPopMgmtMIB,
       "ciscoPopMgmtMIBObjects": ciscoPopMgmtMIBObjects,
       "cpmDS0Usage": cpmDS0Usage,
       "cpmDS0UsageTable": cpmDS0UsageTable,
       "cpmDS0UsageEntry": cpmDS0UsageEntry,
       "cpmDS1SlotIndex": cpmDS1SlotIndex,
       "cpmDS1PortIndex": cpmDS1PortIndex,
       "cpmChannelIndex": cpmChannelIndex,
       "cpmConfiguredType": cpmConfiguredType,
       "cpmDS0CallType": cpmDS0CallType,
       "cpmL2Encapsulation": cpmL2Encapsulation,
       "cpmCallCount": cpmCallCount,
       "cpmTimeInUse": cpmTimeInUse,
       "cpmInOctets": cpmInOctets,
       "cpmOutOctets": cpmOutOctets,
       "cpmInPackets": cpmInPackets,
       "cpmOutPackets": cpmOutPackets,
       "cpmAssociatedInterface": cpmAssociatedInterface,
       "cpmISDNCfgBChanInUseForAnalog": cpmISDNCfgBChanInUseForAnalog,
       "cpmISDNCfgBChannelsInUse": cpmISDNCfgBChannelsInUse,
       "cpmActiveDS0s": cpmActiveDS0s,
       "cpmPPPCalls": cpmPPPCalls,
       "cpmV120Calls": cpmV120Calls,
       "cpmV110Calls": cpmV110Calls,
       "cpmActiveDS0sHighWaterMark": cpmActiveDS0sHighWaterMark,
       "cpmDS1DS0UsageTable": cpmDS1DS0UsageTable,
       "cpmDS1DS0UsageEntry": cpmDS1DS0UsageEntry,
       "cpmDS1UsageSlotIndex": cpmDS1UsageSlotIndex,
       "cpmDS1UsagePortIndex": cpmDS1UsagePortIndex,
       "cpmDS1ActiveDS0s": cpmDS1ActiveDS0s,
       "cpmDS1ActiveDS0sHighWaterMark": cpmDS1ActiveDS0sHighWaterMark,
       "cpmDS1TotalAnalogCalls": cpmDS1TotalAnalogCalls,
       "cpmDS1TotalDigitalCalls": cpmDS1TotalDigitalCalls,
       "cpmDS1TotalV110Calls": cpmDS1TotalV110Calls,
       "cpmDS1TotalV120Calls": cpmDS1TotalV120Calls,
       "cpmDS1TotalCalls": cpmDS1TotalCalls,
       "cpmDS1TotalTimeInUse": cpmDS1TotalTimeInUse,
       "cpmDS1CurrentIdle": cpmDS1CurrentIdle,
       "cpmDS1CurrentOutOfService": cpmDS1CurrentOutOfService,
       "cpmDS1CurrentBusyout": cpmDS1CurrentBusyout,
       "cpmDS1InOctets": cpmDS1InOctets,
       "cpmDS1OutOctets": cpmDS1OutOctets,
       "cpmDS1InPackets": cpmDS1InPackets,
       "cpmDS1OutPackets": cpmDS1OutPackets,
       "cpmSW56CfgBChannelsInUse": cpmSW56CfgBChannelsInUse,
       "cpmISDNCfgBChanInUseForVoice": cpmISDNCfgBChanInUseForVoice,
       "cpmCASCfgBChanInUseForVoice": cpmCASCfgBChanInUseForVoice,
       "cpmISDNCfgActiveDChannels": cpmISDNCfgActiveDChannels,
       "cpmISDNCfgBChannelsTimeInUse": cpmISDNCfgBChannelsTimeInUse,
       "cpmISDNCfgBChannelsTimeInUseAnlg": cpmISDNCfgBChannelsTimeInUseAnlg,
       "cpmISDNCfgBChannelCalls": cpmISDNCfgBChannelCalls,
       "cpmISDNCfgBChannelAnalogCalls": cpmISDNCfgBChannelAnalogCalls,
       "cpmTotalISDNSyncPPPCalls": cpmTotalISDNSyncPPPCalls,
       "cpmCallFailure": cpmCallFailure,
       "cpmISDNCallsRejected": cpmISDNCallsRejected,
       "cpmModemCallsRejected": cpmModemCallsRejected,
       "cpmISDNCallsClearedAbnormally": cpmISDNCallsClearedAbnormally,
       "cpmModemCallsClearedAbnormally": cpmModemCallsClearedAbnormally,
       "cpmISDNNoResource": cpmISDNNoResource,
       "cpmModemNoResource": cpmModemNoResource,
       "cpmActiveCallSummary": cpmActiveCallSummary,
       "cpmActiveCallSummaryTable": cpmActiveCallSummaryTable,
       "cpmActiveCallSummaryEntry": cpmActiveCallSummaryEntry,
       "cpmActiveCallStartTimeIndex": cpmActiveCallStartTimeIndex,
       "cpmActiveCallSummaryIndex": cpmActiveCallSummaryIndex,
       "cpmActiveUserID": cpmActiveUserID,
       "cpmActiveUserIpAddr": cpmActiveUserIpAddr,
       "cpmActiveCallType": cpmActiveCallType,
       "cpmActiveModemSlot": cpmActiveModemSlot,
       "cpmActiveModemPort": cpmActiveModemPort,
       "cpmActiveCallDuration": cpmActiveCallDuration,
       "cpmActiveEntrySlot": cpmActiveEntrySlot,
       "cpmActiveEntryPort": cpmActiveEntryPort,
       "cpmActiveEntryChannel": cpmActiveEntryChannel,
       "cpmActiveRemotePhoneNumber": cpmActiveRemotePhoneNumber,
       "cpmActiveLocalPhoneNumber": cpmActiveLocalPhoneNumber,
       "cpmActiveTTYNumber": cpmActiveTTYNumber,
       "cpmCallHistorySummary": cpmCallHistorySummary,
       "cpmCallHistorySummaryTableMaxLength": cpmCallHistorySummaryTableMaxLength,
       "cpmCallHistorySummaryRetainTimer": cpmCallHistorySummaryRetainTimer,
       "cpmCallHistorySummaryTable": cpmCallHistorySummaryTable,
       "cpmCallHistorySummaryEntry": cpmCallHistorySummaryEntry,
       "cpmCallDisconnectTimeIndex": cpmCallDisconnectTimeIndex,
       "cpmCallStartTimeIndex": cpmCallStartTimeIndex,
       "cpmCallHistorySummaryIndex": cpmCallHistorySummaryIndex,
       "cpmUserID": cpmUserID,
       "cpmUserIpAddr": cpmUserIpAddr,
       "cpmCallType": cpmCallType,
       "cpmModemSlot": cpmModemSlot,
       "cpmModemPort": cpmModemPort,
       "cpmCallDuration": cpmCallDuration,
       "cpmEntrySlot": cpmEntrySlot,
       "cpmEntryPort": cpmEntryPort,
       "cpmEntryChannel": cpmEntryChannel,
       "cpmRemotePhoneNumber": cpmRemotePhoneNumber,
       "cpmLocalPhoneNumber": cpmLocalPhoneNumber,
       "cpmTTYNumber": cpmTTYNumber,
       "cpmDS0Status": cpmDS0Status,
       "cpmDS0BusyoutNotifyEnable": cpmDS0BusyoutNotifyEnable,
       "cpmDS0StatusTable": cpmDS0StatusTable,
       "cpmDS0StatusEntry": cpmDS0StatusEntry,
       "cpmDS0OperStatus": cpmDS0OperStatus,
       "cpmDS0BusyoutAdminStatus": cpmDS0BusyoutAdminStatus,
       "cpmDS0BusyoutAllow": cpmDS0BusyoutAllow,
       "cpmDS0BusyoutStatus": cpmDS0BusyoutStatus,
       "cpmDS0BusyoutSource": cpmDS0BusyoutSource,
       "cpmDS0BusyoutTime": cpmDS0BusyoutTime,
       "cpmDS0ConfigFunction": cpmDS0ConfigFunction,
       "cpmDS0InterfaceIndex": cpmDS0InterfaceIndex,
       "cpmDS1LoopbackNotifyConfig": cpmDS1LoopbackNotifyConfig,
       "cpmDS1LoopbackNotifyEnable": cpmDS1LoopbackNotifyEnable,
       "cpmCallVolume": cpmCallVolume,
       "cpmCallVolSuccISDNDigital": cpmCallVolSuccISDNDigital,
       "cpmCallVolAnalogCallClearedNormally": cpmCallVolAnalogCallClearedNormally,
       "cPopMgmtMIBNotificationPrefix": cPopMgmtMIBNotificationPrefix,
       "cpmNotifications": cpmNotifications,
       "cpmDS0BusyoutNotification": cpmDS0BusyoutNotification,
       "cpmDS1LoopbackNotification": cpmDS1LoopbackNotification,
       "cpmMIBConformance": cpmMIBConformance,
       "cpmMIBCompliances": cpmMIBCompliances,
       "cpmMIBCompliance": cpmMIBCompliance,
       "cpmMIBComplianceRev1": cpmMIBComplianceRev1,
       "cpmComplianceRev2": cpmComplianceRev2,
       "cpmMIBComplianceRev3": cpmMIBComplianceRev3,
       "cpmMIBComplianceRev4": cpmMIBComplianceRev4,
       "cpmMIBComplianceRev5": cpmMIBComplianceRev5,
       "cpmMIBGroups": cpmMIBGroups,
       "cpmDS0UsageGroup": cpmDS0UsageGroup,
       "cpmCallFailureGroup": cpmCallFailureGroup,
       "cpmActiveCallSummaryGroup": cpmActiveCallSummaryGroup,
       "cpmCallHistorySummaryGroup": cpmCallHistorySummaryGroup,
       "cpmDS0UsageGroupRev1": cpmDS0UsageGroupRev1,
       "cpmDS0UsageGroupRev2": cpmDS0UsageGroupRev2,
       "cpmDS1UsageGroup": cpmDS1UsageGroup,
       "cpmSystemGroup": cpmSystemGroup,
       "cpmDS0StatusGroup": cpmDS0StatusGroup,
       "cpmNotificationGroup": cpmNotificationGroup,
       "cpmDS1LoopbackNotifyConfigGroup": cpmDS1LoopbackNotifyConfigGroup,
       "cpmCallVolumeGroup": cpmCallVolumeGroup,
       "cpmNotificationGroupRev1": cpmNotificationGroupRev1}
)
